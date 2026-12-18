import pytest

from app import Figure, main


@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


def test_figure_length():
    assert Figure("квадрат", 10).get_figure_length == 10


def test_square_angles():
    assert Figure("квадрат", 10).get_angles == [90, 90, 90, 90]


def test_rectangle_angles():
    assert Figure("прямокутник", 10).get_angles == [90, 90, 90, 90]


def test_triangle_angles():
    assert Figure("трикутник", 10).get_angles == [60, 60, 60]


@pytest.mark.parametrize("figure_type", ["коло", "ромб", "", None])
def test_invalid_type(figure_type):
    with pytest.raises(ValueError):
        Figure(figure_type, 10)


@pytest.mark.parametrize("length", ["10", None, True])
def test_invalid_length_type(length):
    with pytest.raises(TypeError):
        Figure("квадрат", length)


@pytest.mark.parametrize("length", [0, -1])
def test_invalid_length_value(length):
    with pytest.raises(ValueError):
        Figure("квадрат", length)


def test_main_prints_triangle(capsys):
    main()
    assert "трикутник [60, 60, 60]" in capsys.readouterr().out
