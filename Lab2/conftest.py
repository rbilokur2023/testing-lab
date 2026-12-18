import pytest

from app import Figure


@pytest.fixture
def length():
    return 10


@pytest.fixture
def figure(length):
    return Figure("квадрат", length)


@pytest.fixture(scope="module")
def allowed_figures():
    return Figure.FIGURES
