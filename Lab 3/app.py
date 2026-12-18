class Figure:
    FIGURES = ("квадрат", "прямокутник", "трикутник")

    def __init__(self, figure_type, length):
        if not isinstance(figure_type, str) or figure_type not in self.FIGURES:
            raise ValueError("Недозволений тип фігури")
        if isinstance(length, bool) or not isinstance(length, (int, float)):
            raise TypeError("Довжина має бути числом")
        if length <= 0:
            raise ValueError("Довжина має бути додатною")
        self.type = figure_type
        self.length = length

    @property
    def get_figure_length(self):
        return self.length

    @property
    def get_angles(self):
        if self.type == "квадрат":
            return [90, 90, 90, 90]
        if self.type == "прямокутник":
            return [90, 90, 90, 90]
        return [60, 60, 60]


def main():
    figure = Figure("трикутник", 10)
    print(figure.type, figure.get_angles)


if __name__ == "__main__":  # pragma: no cover
    main()
