class Figure:
    FIGURES = ("квадрат", "прямокутник", "трикутник")

    def __init__(self, figure_type, length):
        assert figure_type in self.FIGURES, "Невідомий тип фігури"
        assert isinstance(length, (int, float)) and length > 0, "Неправильна довжина"
        self.type = figure_type
        self._length = length

    @property
    def get_figure_length(self):
        return self._length
