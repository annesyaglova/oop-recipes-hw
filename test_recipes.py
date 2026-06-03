import unittest

from recipes import Ingredient


class TestIngredient(unittest.TestCase):
    def test_create_ingredient(self):
        ingredient = Ingredient("Мука", 500, "г")

        self.assertEqual(ingredient.name, "Мука")
        self.assertEqual(ingredient.quantity, 500.0)
        self.assertEqual(ingredient.unit, "г")

    def test_negative_quantity_raises(self):
        with self.assertRaises(ValueError):
            Ingredient("Мука", -10, "г")


if __name__ == "__main__":
    unittest.main()