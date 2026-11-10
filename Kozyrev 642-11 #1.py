class Student:

  def __init__(self, full_name, group, grades=None):
    self.full_name = full_name
    self.group = group

    if grades == None:
      self.grades = []
    else:
      self.grades = grades

  def add_grade(self, grade):

    if grade < 2 or grade > 5:
      raise ValueError("Плохая оценка")
    self.grades.append(grade)

  def average(self):

    if len(self.grades) == 0:
      return None

    total = 0
    for g in self.grades:
      total = total + g

    return total / len(self.grades)

  def is_excellent(self):
    avg = self.average()
    if avg == None:
      return False


    if avg < 4.5:
      return False

    for g in self.grades:
      if g < 4:
        return False

    return True


if __name__ == "__main__":
  student1 = Student("bleeh", "random group1")
  student2 = Student("bleeh2", "random group2")

  student1.add_grade(5)
  student1.add_grade(4)
  student1.add_grade(5)

  student2.add_grade(5)
  student2.add_grade(5)
  student2.add_grade(5)
  student2.add_grade(4)

  print("Студент: " + student1.full_name + ", Группа: " + student1.group)
  print("Средний балл: " + str(student1.average()))
  print("Отличник: " + str(student1.is_excellent()) + "\n")

  print("Студент: " + student2.full_name + ", Группа: " + student2.group)
  print("Средний балл: " + str(student2.average()))
  print("Шикарно!!: " + str(student2.is_excellent()))