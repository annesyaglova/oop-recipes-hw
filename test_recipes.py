import unittest
from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList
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

class TestDietaryRecipe(unittest.TestCase):
    def test_is_suitable_for(self):
        recipe = DietaryRecipe("Салат", [], ["vegan", "gluten-free"])

        self.assertTrue(recipe.is_suitable_for("vegan"))
        self.assertTrue(recipe.is_suitable_for("gluten-free"))
        self.assertFalse(recipe.is_suitable_for("vegetarian"))


class TestShoppingList(unittest.TestCase):
    def test_get_ingredients(self):
        flour = Ingredient("Мука", 500, "г")
        eggs = Ingredient("Яйца", 3, "шт")
        sugar = Ingredient("Сахар", 200, "г")

        recipe1 = Recipe("Пицца", [flour, eggs])
        recipe2 = Recipe("Пирог", [sugar, flour])

        shopping_list = ShoppingList([recipe1, recipe2])
        ingredients = shopping_list.get_ingredients()

        self.assertEqual(len(shopping_list), 3)
        self.assertEqual(ingredients[0], Ingredient("Мука", 1000, "г"))
        self.assertEqual(ingredients[1], Ingredient("Яйца", 3, "шт"))
        self.assertEqual(ingredients[2], Ingredient("Сахар", 200, "г"))
        
if __name__ == "__main__":
    unittest.main()
