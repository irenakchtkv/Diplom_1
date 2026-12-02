from unittest.mock import Mock
import pytest
from praktikum.ingredient import Ingredient


class TestBurger:


    def test_burger_initialization(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.bun is mock_bun

    def test_add_ingredient(self, burger):
        mock_ingredient = Mock(spec=Ingredient)

        burger.add_ingredient(mock_ingredient)

        assert burger.ingredients == [mock_ingredient]

    @pytest.mark.parametrize('index, expected_values', [[0, [1, 2]], [1, [0, 2]], [2, [0, 1]]])
    def test_remove_ingredient(self, burger, mock_ingredients, index, expected_values):
        burger.ingredients = mock_ingredients.copy()

        expected_ingredients = []

        for i in expected_values:
            expected_ingredients.append(mock_ingredients[i])

        burger.remove_ingredient(index)

        assert burger.ingredients == expected_ingredients

    @pytest.mark.parametrize('index, new_index, expected_values', [
        [0, 2, [1, 2, 0]], 
        [1, 0, [1, 0, 2]], 
        [2, 0, [2, 0, 1]], 
        [1, 1, [0, 1, 2]]
        ])
    def test_move_ingredient(self, burger, mock_ingredients, index, new_index, expected_values):
        burger.ingredients = mock_ingredients.copy()

        expected_ingredients = []
        
        for i in expected_values:
            expected_ingredients.append(mock_ingredients[i])

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == expected_ingredients

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected_price', [
        [20, [], 40], 
        [45, [25], 115], 
        [100, [30, 44], 274], 
        [85, [10, 20, 30], 230], 
        [45.5, [14.5], 105.5]
        ])
    def test_get_price(self, burger, mock_bun, bun_price, ingredient_prices, expected_price):
        mock_bun.get_price.return_value = bun_price

        ingredients = []

        for price in ingredient_prices:
            mock_ingredient = Mock(spec=Ingredient)
            mock_ingredient.get_price.return_value = price
            ingredients.append(mock_ingredient)

        burger.ingredients = ingredients

        burger.bun = mock_bun

        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun):
        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.bun = mock_bun

        mock_bun.get_name.return_value = "Угольная"
        mock_bun.get_price.return_value = 110

        mock_ingredient_1.get_type.return_value = "SAUCE"
        mock_ingredient_1.get_name.return_value = "Срирача"
        mock_ingredient_1.get_price.return_value = 30

        mock_ingredient_2.get_type.return_value = "FILLING"
        mock_ingredient_2.get_name.return_value = "Креветка"
        mock_ingredient_2.get_price.return_value = 150

        expected_receipt = (
            "(==== Угольная ====)\n"
            "= sauce Срирача =\n"
            "= filling Креветка =\n"
            "(==== Угольная ====)\n"
            "\n"
            "Price: 400"
        )

        assert burger.get_receipt() == expected_receipt