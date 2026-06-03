import unittest
from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList


class TestIngredient(unittest.TestCase):
    def test_create_ingredient(self):
        ingredient = Ingredient("Мука", 500, "г")
        self.assertEqual(ingredient.name, "Мука")
        self.assertEqual(ingredient.quantity, 500.0)
        self.assertEqual(ingredient.unit, "г")

    def test_str(self):
        ingredient = Ingredient("Мука", 500, "г")
        self.assertEqual(str(ingredient), "Мука: 500.0 г")

    def test_eq_same_name_unit(self):
        a = Ingredient("Мука", 500, "г")
        b = Ingredient("Мука", 200, "г")
        self.assertEqual(a, b)

    def test_eq_different_name(self):
        a = Ingredient("Мука", 500, "г")
        b = Ingredient("Сахар", 500, "г")
        self.assertNotEqual(a, b)

    def test_eq_different_unit(self):
        a = Ingredient("Мука", 500, "г")
        b = Ingredient("Мука", 500, "кг")
        self.assertNotEqual(a, b)

    def test_negative_quantity_raises(self):
        with self.assertRaises(ValueError):
            Ingredient("Мука", -10, "г")


class TestRecipe(unittest.TestCase):
    def test_create_recipe(self):
        flour = Ingredient("Мука", 500, "г")
        eggs = Ingredient("Яйца", 3, "шт")
        recipe = Recipe("Пицца", [flour, eggs])

        self.assertEqual(recipe.title, "Пицца")
        self.assertEqual(recipe.ingredients, [flour, eggs])

    def test_add_ingredient_new(self):
        recipe = Recipe("Пицца")
        flour = Ingredient("Мука", 500, "г")
        recipe.add_ingredient(flour)

        self.assertEqual(len(recipe), 1)
        self.assertEqual(recipe.ingredients[0], flour)

    def test_add_ingredient_sum_same(self):
        recipe = Recipe("Пицца")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe.add_ingredient(Ingredient("Мука", 200, "г"))

        self.assertEqual(len(recipe), 1)
        self.assertEqual(recipe.ingredients[0], Ingredient("Мука", 700, "г"))

    def test_scale_returns_new_object(self):
        flour = Ingredient("Мука", 500, "г")
        eggs = Ingredient("Яйца", 3, "шт")
        recipe = Recipe("Пицца", [flour, eggs])

        scaled = recipe.scale(2)

        self.assertIsInstance(scaled, Recipe)
        self.assertIsNot(scaled, recipe)
        self.assertEqual(recipe.ingredients[0], Ingredient("Мука", 500, "г"))
        self.assertEqual(scaled.ingredients[0], Ingredient("Мука", 1000, "г"))
        self.assertEqual(scaled.ingredients[1], Ingredient("Яйца", 6, "шт"))

    def test_scale_invalid_ratio(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        with self.assertRaises(ValueError):
            recipe.scale(0)

        with self.assertRaises(ValueError):
            recipe.scale(-1)

    def test_len_unique_ingredients(self):
        recipe = Recipe("Пицца")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe.add_ingredient(Ingredient("Мука", 200, "г"))
        recipe.add_ingredient(Ingredient("Яйца", 3, "шт"))

        self.assertEqual(len(recipe), 2)


class TestDietaryRecipe(unittest.TestCase):
    def test_is_suitable_for(self):
        recipe = DietaryRecipe("Салат", [], ["vegan", "gluten-free"])

        self.assertTrue(recipe.is_suitable_for("vegan"))
        self.assertTrue(recipe.is_suitable_for("gluten-free"))
        self.assertFalse(recipe.is_suitable_for("vegetarian"))


class TestShoppingList(unittest.TestCase):
    def test_add_recipe(self):
        shopping_list = ShoppingList()
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        shopping_list.add_recipe(recipe, 1)

        self.assertEqual(len(shopping_list.recipes), 1)
        self.assertEqual(shopping_list.recipes[0][0], recipe)
        self.assertEqual(shopping_list.recipes[0][1], 1)

    def test_add_recipe_invalid_portions(self):
        shopping_list = ShoppingList()
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        with self.assertRaises(ValueError):
            shopping_list.add_recipe(recipe, 0)

        with self.assertRaises(ValueError):
            shopping_list.add_recipe(recipe, -1)

    def test_remove_recipe(self):
        recipe1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        recipe2 = Recipe("Пирог", [Ingredient("Сахар", 200, "г")])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe1, 1)
        shopping_list.add_recipe(recipe2, 1)

        shopping_list.remove_recipe("Пицца")

        self.assertEqual(len(shopping_list.recipes), 1)
        self.assertEqual(shopping_list.recipes[0][0].title, "Пирог")

    def test_remove_recipe_missing(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe, 1)

        shopping_list.remove_recipe("Суп")

        self.assertEqual(len(shopping_list.recipes), 1)

    def test_get_list(self):
        recipe1 = Recipe("Пицца", [Ingredient("Мука", 500, "г"), Ingredient("Яйца", 3, "шт")])
        recipe2 = Recipe("Пирог", [Ingredient("Мука", 200, "г"), Ingredient("Сахар", 100, "г")])
        shopping_list = ShoppingList()
        shopping_list.add_recipe(recipe1, 1)
        shopping_list.add_recipe(recipe2, 1)

        result = shopping_list.get_list()

        self.assertEqual(result[0], Ingredient("Мука", 700, "г"))
        self.assertEqual(result[1], Ingredient("Сахар", 100, "г"))
        self.assertEqual(result[2], Ingredient("Яйца", 3, "шт"))

    def test_add_shopping_lists(self):
        sl1 = ShoppingList()
        sl2 = ShoppingList()
        sl1.add_recipe(Recipe("Пицца", [Ingredient("Мука", 500, "г")]), 1)
        sl2.add_recipe(Recipe("Пирог", [Ingredient("Сахар", 200, "г")]), 1)

        result = sl1 + sl2

        self.assertIsInstance(result, ShoppingList)
        self.assertEqual(len(sl1.recipes), 1)
        self.assertEqual(len(sl2.recipes), 1)
        self.assertEqual(len(result.recipes), 2)

if __name__ == "__main__":
    unittest.main()
