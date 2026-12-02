from praktikum.burger import Burger
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestBurger:


    def test_burger_initialization(self):

        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []


    def test_set_buns(self):

        burger = Burger()

        mock_bun = Mock(spec=Bun)

        burger.set_buns(mock_bun)

        assert burger.bun is mock_bun


    def test_add_ingredient(self):

        burger = Burger()

        mock_ingredient = Mock(spec=Ingredient)

        burger.add_ingredient(mock_ingredient)

        assert burger.ingredients == [mock_ingredient]


    def test_remove_ingredient(self):

        burger = Burger()

        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        mock_ingredient_3 = Mock(spec=Ingredient)

        burger.ingredients = [mock_ingredient_1, mock_ingredient_2, mock_ingredient_3]

        burger.remove_ingredient(1)

        assert burger.ingredients == [mock_ingredient_1, mock_ingredient_3]


    def test_move_ingredient(self):

        burger = Burger()
        
        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)
        mock_ingredient_3 = Mock(spec=Ingredient)
        
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2, mock_ingredient_3]

        burger.move_ingredient(0, 2)

        assert burger.ingredients == [mock_ingredient_2, mock_ingredient_3, mock_ingredient_1]


    def test_get_price(self):

        burger = Burger()

        mock_bun = Mock(spec=Bun)
        mock_ingredient_1 = Mock(spec=Ingredient)
        mock_ingredient_2 = Mock(spec=Ingredient)

        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.bun = mock_bun
        
        mock_bun.get_price.return_value = 80
        mock_ingredient_1.get_price.return_value = 50
        mock_ingredient_2.get_price.return_value = 66

        assert burger.get_price() == 276


    def test_get_receipt(self):

        burger = Burger()
        
        mock_bun = Mock(spec=Bun)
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