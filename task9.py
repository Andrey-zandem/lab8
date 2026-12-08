class Person:
    def __init__(self, age: int):
        self._age = age

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int):
        if value < 0:
            raise ValueError("Возраст не может быть отрицательным")

        self._age = value


person = Person(10)

print(person.age)  # Получаем значение
person.age = -25    # Изменяем значение
print(person.age)
