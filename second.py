class Rectangle:

  def __init__(self, width, height):
    if width <= 0 or height <= 0:
      raise ValueError("Ширина и высота должны быть больше нуля")
    self.width = width
    self.height = height

  def area(self):
    return self.width * self.height

  def perimeter(self):
    return 2 * (self.width + self.height)

  def scale(self, factor):
    if factor <= 0:
      raise ValueError("Фактор должен быть положительным")
    self.width = self.width * factor
    self.height = self.height * factor


if __name__ == "__main__":

  rect = Rectangle(3, 4)

  print("Прямоугольник со сторонами: " + str(rect.width) + " и " + str(rect.height))
  print("Площадь: " + str(rect.area()))
  print("Периметр: " + str(rect.perimeter()))

  rect.scale(2)

  print("")
  print("После scale(2) стороны: " + str(rect.width) + " и " + str(rect.height))
  print("Новая площадь: " + str(rect.area()))