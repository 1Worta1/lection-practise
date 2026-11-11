class ShoppingCart:

  def __init__(self):
    self.items = []

  def add_item(self, name, price, qty=1):
    if price <= 0 or qty <= 0:
      raise ValueError("Цена и количество должны быть больше нуля")

    found = False
    for item in self.items:
      if item["name"] == name:
        item["qty"] = item["qty"] + qty
        found = True
        break

    if found == False:
      new_item = {"name": name, "price": price, "qty": qty}
      self.items.append(new_item)

  def remove_item(self, name, qty=1):
    item_to_remove = None
    for item in self.items:
      if item["name"] == name:
        item_to_remove = item
        break

    if item_to_remove == None:
      raise KeyError("Такого товара нет в корзине")

    item_to_remove["qty"] = item_to_remove["qty"] - qty

    if item_to_remove["qty"] <= 0:
      self.items.remove(item_to_remove)

  def total_price(self):
    total = 0
    for item in self.items:
      cost = item["price"] * item["qty"]
      total = total + cost
    return total

  def __str__(self):
    if len(self.items) == 0:
      return "Корзина пуста"

    result_lines = []
    for item in self.items:
      line = (
          item["name"]
          + " - "
          + str(item["price"])
          + " руб. (шт: "
          + str(item["qty"])
          + ")"
      )
      result_lines.append(line)

    return "\n".join(result_lines)


if __name__ == "__main__":
  cart = ShoppingCart()
  cart.add_item("Яблоки", 100.0, 5)
  cart.add_item("Молоко", 80.0, 2)
  cart.add_item("Хлеб", 50.0, 1)

  print("Содержимое корзины после добавления:")
  print(cart)
  print("Итоговая сумма: " + str(cart.total_price()) + "\n")

  cart.remove_item("Яблоки", 2)

  print("После частичного удаления яблок:")
  print(cart)
  print("Итоговая сумма: " + str(cart.total_price()))