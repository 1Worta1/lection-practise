import random

class Person:
    start_hp = 10
    hp_per_lvl = 5
    hand_attack = (0, 3)
    person_name = "Персонаж"
    durs = ""

    def __init__(self, lvl: int):
        self.lvl = lvl
        self.attack = tuple(self.hand_attack)
        self.bonus_attack = 0
        self.max_hp = self.start_hp + self.hp_per_lvl * (lvl - 1)
        self.hp = self.max_hp
        self.name = self.person_name
        self.items = []

    def level_up(self):
        self.lvl += 1
        self.max_hp += self.hp_per_lvl


    def is_alive(self):
        return self.hp > 0

    def get_damage(self):
        base = random.randint(*self.attack)
        if base == 0:
            return 0
        return max(1, base + self.bonus_attack)

    def take_damage(self, damage: int):
        actual = max(0, damage)
        self.hp = max(0, self.hp - actual)
        return actual



    def __str__(self):
        return (
            f"{self.name} | Уровень: {self.lvl} | "
            f"Здоровье: {self.hp}/{self.max_hp} | Атака: {self.attack}"
        )


class Hero(Person):
    start_hp = 15
    hp_per_lvl = 6
    hand_attack = (1, 3)
    person_name = "Иван Золо"
    durs = "Главный герой"

    def get_damage(self):
        base = random.randint(*self.attack)
        if base == 0:
            return 0
        level_bonus = (self.lvl - 1) // 3
        return base + level_bonus + self.bonus_attack


class Enemy(Person):
    start_hp = 8
    hand_attack = (0, 4)
    person_name = "Мент"


class MiniBoss(Person):
    start_hp = 14
    hand_attack = (1, 5)
    person_name = "Майор"


class FinalBoss(Person):
    start_hp = 20
    hand_attack = (2, 6)
    person_name = "Екатерина Мизулина"


def create_enemy(battle_num: int):
    if battle_num == 10:
        return FinalBoss(lvl=3)
    if battle_num == 5:
        return MiniBoss(lvl=2)
    enemy_lvl = max(1, (battle_num + 1) // 2)
    return Enemy(lvl=enemy_lvl)