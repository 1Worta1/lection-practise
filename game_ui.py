import tkinter as tk
from tkinter import ttk
from entities import Hero, create_enemy


INTRO_TEXTS = [
    "Это был обычный вечер...\nИван Золо (2004) шёл домой записывать тиктоки.",
    "День закончился как обычно...\nНаше время: поступило обвинение в пропаганде и символике.",
    "Впереди 10 стычек.\nНужно продержаться и сбежать.",
]


class GameApp:
    def __init__(self, root, total_battles=10):
        self.root = root
        self.root.title("FREE IVAN ZOLO")
        self.root.configure(bg="black")
        self.root.geometry("720x430")

        self.total_battles = total_battles
        self.battle_num = 1
        self.stage = "intro"       # intro / battle / between / over
        self.hero = None
        self.enemy = None
        self.inventory = []


        self.intro_index = 0
        self.char_index = 0
        self.timer_id = None

        self._build_widgets()
        self._bind_keys()
        self.start_intro()

    def _build_widgets(self):
        self.title_label = tk.Label(
            self.root, bg="black", fg="white", font=("Courier", 15, "bold")
        )
        self.title_label.pack(pady=(14, 4))

        self.enemy_label = tk.Label(
            self.root, bg="black", fg="#7CFC00", font=("Courier", 12)
        )
        self.enemy_label.pack()

        self.log_box = tk.Text(
            self.root,
            width=72,
            height=11,
            bg="black",
            fg="white",
            font=("Courier", 12),
            bd=2,
            relief="solid",
            state="disabled",
        )
        self.log_box.pack(padx=20, pady=12)

        hp_frame = tk.Frame(self.root, bg="black")
        hp_frame.pack(pady=4)

        self.hp_label = tk.Label(
            hp_frame, bg="black", fg="yellow", font=("Courier", 12, "bold")
        )
        self.hp_label.pack(side="left", padx=(0, 10))

        self.hp_bar = ttk.Progressbar(hp_frame, length=240, mode="determinate")
        self.hp_bar.pack(side="left")

        bottom = tk.Frame(self.root, bg="black")
        bottom.pack(fill="x", side="bottom", padx=20, pady=12)

        self.hint_label = tk.Label(
            bottom, bg="black", fg="#bbbbbb", font=("Courier", 10), justify="left"
        )
        self.hint_label.pack(side="left")

        self.restart_btn = tk.Button(
            bottom,
            text="Рестарт",
            command=self.restart_game,
            bg="#222222",
            fg="white",
            font=("Courier", 10, "bold"),
        )
        self.restart_btn.pack(side="right")

    def _bind_keys(self):
        self.root.bind("<space>", lambda e: self.on_main_key())
        self.root.bind("<Return>", lambda e: self.on_main_key())
        self.root.bind("p", lambda e: self.do_parry())
        self.root.bind("w", lambda e: self.do_wait())
        self.root.bind("i", lambda e: self.do_item())
        self.root.bind("n", lambda e: self.next_battle(rest=False))
        self.root.bind("r", lambda e: self.on_r_key())
        self.root.bind("s", lambda e: self.skip_intro())

    def write_log(self, text, clear=False):
        self.log_box.configure(state="normal")
        if clear:
            self.log_box.delete("1.0", "end")
        self.log_box.insert("end", text + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def update_status(self):
        if self.stage == "intro":
            self.title_label.configure(text="ВСТУПЛЕНИЕ")
            self.enemy_label.configure(text="")
            self.hp_label.configure(text="")
            self.hp_bar["value"] = 0
            self.hint_label.configure(text="[Space/Enter] Далее   [S] Пропустить")
            return

        self.title_label.configure(
            text=f"БОЙ {self.battle_num}/{self.total_battles}"
        )
        self.enemy_label.configure(
            text=f"{self.enemy.name} (Ур. {self.enemy.lvl}) — HP: {self.enemy.hp}/{self.enemy.max_hp}"
        )
        self.hp_label.configure(
            text=f"{self.hero.name} Ур.{self.hero.lvl} HP: {self.hero.hp}/{self.hero.max_hp}"
        )
        self.hp_bar["maximum"] = max(1, self.hero.max_hp)
        self.hp_bar["value"] = self.hero.hp

        if self.stage == "battle":
            self.hint_label.configure(
                text="[Space/Enter] Атака  [P] Парирование  [W] Простой  [I] Предмет"
            )
        elif self.stage == "between":
            self.hint_label.configure(text="[N] Дальше  [R] Отдохнуть и дальше")
        else:
            self.hint_label.configure(text="Игра окончена — [R] или кнопка «Рестарт»")


    def start_intro(self):
        self.stage = "intro"
        self.intro_index = 0
        self.char_index = 0
        self.update_status()
        self._type_char()

    def _type_char(self):
        text = INTRO_TEXTS[self.intro_index]
        self.write_log(text[: self.char_index], clear=True)
        if self.char_index < len(text):
            self.char_index += 1
            self.timer_id = self.root.after(30, self._type_char)
        else:
            self.timer_id = None

    def skip_intro(self):
        if self.stage == "intro":
            self._stop_timer()
            self.start_battle_mode()

    def _stop_timer(self):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None


    def start_battle_mode(self):
        self._stop_timer()
        self.battle_num = 1
        self.hero = Hero(lvl=1)
        self.inventory = ["Костыль", "Чай"]
        self._load_enemy()

    def _load_enemy(self):
        self.enemy = create_enemy(self.battle_num)
        self.stage = "battle"
        self.write_log(f"Начинается бой с {self.enemy.name}!", clear=True)
        self.update_status()

    def restart_game(self):
        self.start_battle_mode()

    def on_main_key(self):
        if self.stage == "intro":
            text = INTRO_TEXTS[self.intro_index]
            if self.timer_id is not None:
                self._stop_timer()
                self.write_log(text, clear=True)
            elif self.intro_index + 1 < len(INTRO_TEXTS):
                self.intro_index += 1
                self.char_index = 0
                self._type_char()
            else:
                self.start_battle_mode()
        elif self.stage == "battle":
            self.do_attack()

    def on_r_key(self):
        if self.stage == "between":
            self.next_battle(rest=True)
        elif self.stage == "over":
            self.restart_game()

    def do_attack(self):
        if self.stage != "battle":
            return
        dmg = self.hero.get_damage()
        if dmg == 0:
            self.write_log(f"{self.hero.name} промахнулся.")
        else:
            actual = self.enemy.take_damage(dmg)
            self.write_log(f"{self.hero.name} нанёс {actual} урона.")
        self._after_hero_action(enemy_attacks=True)

    def do_parry(self):
        if self.stage != "battle":
            return
        incoming = self.enemy.get_damage()
        if incoming == 0:
            self.write_log(f"{self.enemy.name} промахнулся.")
        elif incoming <= 3:
            actual = self.enemy.take_damage(incoming)
            self.write_log(f"Парирование! Возвращено {actual} урона.")
        else:
            reduced = max(1, round(incoming * 0.25))
            actual = self.hero.take_damage(reduced)
            self.write_log(f"Блок: получено {actual} вместо {incoming}.")
        self._after_hero_action(enemy_attacks=False)

    def do_wait(self):
        if self.stage != "battle":
            return
        self.write_log(f"{self.hero.name} концентрируется.")
        self._after_hero_action(enemy_attacks=True)

    def do_item(self):
        if self.stage != "battle":
            return
        if not self.inventory:
            self.write_log("Предметов больше нет.")
            self._after_hero_action(enemy_attacks=True)
            return

        item = self.inventory.pop(0)
        if item == "Чай":
            healed = min(self.hero.max_hp - self.hero.hp, 12)
            self.hero.hp += healed
            self.write_log(f"Чай: +{healed} HP.")
        else:
            self.hero.bonus_attack += 2
            self.write_log(f"{item}: +2 к атаке.")
        self._after_hero_action(enemy_attacks=True)

    def _after_hero_action(self, enemy_attacks):
        if self.enemy.is_alive() and enemy_attacks:
            dmg = self.enemy.get_damage()
            if dmg == 0:
                self.write_log(f"{self.enemy.name} промахнулся.")
            else:
                actual = self.hero.take_damage(dmg)
                self.write_log(f"{self.enemy.name} нанёс {actual} урона.")

        if not self.hero.is_alive():
            self.write_log(f"{self.hero.name} проиграл. Игра окончена.")
            self.stage = "over"
        elif not self.enemy.is_alive():
            self.hero.level_up()
            self.write_log(f"Победа! Новый уровень: {self.hero.lvl}.")
            if self.battle_num >= self.total_battles:
                self.write_log("Вы прошли все бои и сбежали!")
                self.stage = "over"
            else:
                self.stage = "between"

        self.update_status()

    def next_battle(self, rest=False):
        if self.stage != "between":
            return
        if rest:
            self.hero.hp = self.hero.max_hp
            self.write_log("Герой отдохнул.")
        self.battle_num += 1
        self._load_enemy()