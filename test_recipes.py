import unittest
from recipes import Ingredient, Recipe

class TestIngredient(unittest.TestCase):
    def test_create_ingredient(self):
        ingredient = Ingredient("Мука", 500, "г")

        self.assertEqual(ingredient.name, "Мука")
        self.assertEqual(ingredient.quantity, 500.0)
        self.assertEqual(ingredient.unit, "г")

    def test_negative_quantity_raises(self):
        with self.assertRaises(ValueError):
            Ingredient("Мука", -10, "г")

class TestRecipe(unittest.TestCase):
    def test_add_ingredient_and_len(self):
        recipe = Recipe("Пицца")
        self.assertEqual(len(recipe), 0)

        flour = Ingredient("Мука", 500, "г")
        recipe.add_ingredient(flour)

        self.assertEqual(len(recipe), 1)
        self.assertEqual(recipe.ingredients[0], flour)

    def test_scale(self):
        flour = Ingredient("Мука", 500, "г")
        eggs = Ingredient("Яйца", 3, "шт")
        recipe = Recipe("Пицца", [flour, eggs])

        scaled = recipe.scale(2)

        self.assertIsInstance(scaled, Recipe)
        self.assertEqual(scaled.title, "Пицца")
        self.assertEqual(len(scaled), 2)

        self.assertEqual(scaled.ingredients[0].quantity, 1000.0)
        self.assertEqual(scaled.ingredients[1].quantity, 6.0)
if __name__ == "__main__":
    unittest.main()
