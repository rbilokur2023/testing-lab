VOWELS = set("aeiouаеєиіїоуюя")


class Figure:
    ANGLES = {
        "квадрат": [90, 90, 90, 90],
        "прямокутник": [90, 90, 90, 90],
        "трикутник": [60, 60, 60],  # рівносторонній
    }

    def __init__(self, figure_type, length):
        if figure_type not in self.ANGLES:
            raise ValueError("Невідомий тип фігури")
        if length <= 0:
            raise ValueError("Довжина має бути більшою за нуль")
        self._type = figure_type
        self._length = length

    @property
    def get_figure_type(self):
        return self._type

    @property
    def get_figure_length(self):
        return self._length

    def get_angles(self):
        return list(self.ANGLES[self._type])


def create_name(name):
    if not name:
        raise ValueError("Ім'я не може бути порожнім")
    return name


def check_number(number):
    assert number > 0, "Число має бути більшим за нуль!"
    return number


def count_symbols(text: str) -> int:
    return len(text)


def count_vowels(text: str) -> int:
    return sum(1 for char in text.lower() if char in VOWELS)


def divide(a, b):
    return a / b


def input_square():
    number = int(input("Введіть число: "))
    return number ** 2


if __name__ == "__main__":
    for figure in (Figure("квадрат", 5), Figure("прямокутник", 10), Figure("трикутник", 3)):
        print(figure.get_figure_type, figure.get_figure_length, figure.get_angles())
    for value in (5, -1):
        try:
            print(f"Число {check_number(value)} правильне")
        except AssertionError as error:
            print(f"Число {value}: {error}")
