import pytest

from app import Figure


@pytest.mark.unit
def test_triangle_type():
    assert Figure("трикутник", 4).type == "трикутник"


@pytest.mark.unit
def test_figure_fixture(figure):
    assert figure.type == "квадрат"
    assert figure.get_figure_length == 10


@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.mark.parametrize("figure_type", ["коло", "ромб", "", None])
def test_invalid_type(figure_type):
    with pytest.raises(AssertionError):
        Figure(figure_type, 1)


@pytest.mark.parametrize("length", [0, -1, "5", None])
def test_invalid_length(length):
    with pytest.raises(AssertionError):
        Figure("квадрат", length)


def test_figures_count(allowed_figures):
    assert len(allowed_figures) == 3


def test_figures_content(allowed_figures):
    assert "квадрат" in allowed_figures
