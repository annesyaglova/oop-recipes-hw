class Ingredient:
    def __init__(self, name, quantity, unit):
        if quantity < 0:
            raise ValueError("quantity must be non-negative")
        self.name = name
        self.quantity = float(quantity)
        self.unit = unit

    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self):
        return f"Ingredient({self.name!r}, {self.quantity!r}, {self.unit!r})"

    def __eq__(self, other):
        return (
            isinstance(other, Ingredient)
            and self.name == other.name
            and self.unit == other.unit
        )


class Recipe:
    def __init__(self, title, ingredients=None):
        self.title = title
        self.ingredients = ingredients or []

    def add_ingredient(self, ingredient):
        for existing in self.ingredients:
            if existing.name == ingredient.name and existing.unit == ingredient.unit:
                existing.quantity += ingredient.quantity
                return
        self.ingredients.append(ingredient)

    def scale(self, ratio):
        if ratio <= 0:
            raise ValueError("ratio must be positive")
        scaled_ingredients = [
            Ingredient(i.name, i.quantity * ratio, i.unit)
            for i in self.ingredients
        ]
        return Recipe(self.title, scaled_ingredients)

    def __len__(self):
        return len(self.ingredients)


class DietaryRecipe(Recipe):
    def __init__(self, title, ingredients=None, dietary_restrictions=None):
        super().__init__(title, ingredients)
        self.dietary_restrictions = dietary_restrictions or []

    def is_suitable_for(self, restriction: str) -> bool:
        return restriction in self.dietary_restrictions


class ShoppingList:
    def __init__(self, recipes=None):
        # Храним список кортежей (recipe, portions)
        self.recipes = []
        if recipes:
            # если передали просто рецепты без порций, считаем, что portions = 1
            for recipe in recipes:
                self.recipes.append((recipe, 1))

    def add_recipe(self, recipe, portions):
        if portions <= 0:
            raise ValueError("portions must be positive")
        self.recipes.append((recipe, portions))

    def remove_recipe(self, title):
        # Удаляем все записи с рецептом с таким названием
        self.recipes = [
            (recipe, portions)
            for (recipe, portions) in self.recipes
            if recipe.title != title
        ]

    def get_list(self):
        combined = {}
        for recipe, portions in self.recipes:
            for ing in recipe.ingredients:
                key = (ing.name, ing.unit)
                combined[key] = combined.get(key, 0) + ing.quantity * portions

        result = [
            Ingredient(name, qty, unit)
            for (name, unit), qty in combined.items()
        ]
        # сортировка по названию ингредиента
        result.sort(key=lambda x: x.name)
        return result

    def __add__(self, other):
        # Новый список с объединёнными рецептами
        new = ShoppingList()
        new.recipes = self.recipes + other.recipes
        return new


if __name__ == "__main__":
    # Небольшая ручная проверка
    flour = Ingredient("Мука", 500, "г")
    eggs = Ingredient("Яйца", 3, "шт")
    sugar = Ingredient("Сахар", 200, "г")

    recipe1 = Recipe("Пицца", [flour, eggs])
    recipe2 = Recipe("Пирог", [sugar, Ingredient("Мука", 200, "г")])

    shopping = ShoppingList()
    shopping.add_recipe(recipe1, 1)
    shopping.add_recipe(recipe2, 1)

    for ing in shopping.get_list():
        print(ing)
        