import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient



@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    return Mock(spec=Bun)

@pytest.fixture
def mock_ingredients():
    mock_ingredient_1 = Mock(spec=Ingredient)
    mock_ingredient_2 = Mock(spec=Ingredient)
    mock_ingredient_3 = Mock(spec=Ingredient)

    ingredients = [
        mock_ingredient_1,
        mock_ingredient_2,
        mock_ingredient_3
    ]

    return ingredients