class Ingredient:
    def __init__(self, name: str, quantity: float, unit: str):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self) -> float:
        return self._quantity

    @quantity.setter
    def quantity(self, value: float):
        value = float(value)
        if value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = value

    def __str__(self) -> str:
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self) -> str:
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Ingredient):
            return False
        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title: str, ingredients=None):
        self.title = title
        self.ingredients = []
        if ingredients:
            for ingredient in ingredients:
                self.add_ingredient(ingredient)

    def add_ingredient(self, ingredient):
        for existing in self.ingredients:
            if existing == ingredient:
                existing.quantity += ingredient.quantity
                return
        self.ingredients.append(ingredient)

    def scale(self, ratio):
        if ratio <= 0:
            raise ValueError("ratio должен быть положительным")
        scaled_ingredients = [
            Ingredient(ingredient.name, ingredient.quantity * ratio, ingredient.unit)
            for ingredient in self.ingredients
        ]
        return Recipe(self.title, scaled_ingredients)

    def __len__(self):
        return len(self.ingredients)

class DietaryRecipe(Recipe):
    def __init__(self, title: str, ingredients=None, dietary_restrictions=None):
        super().__init__(title, ingredients)
        self.dietary_restrictions = dietary_restrictions or []

    def is_suitable_for(self, restriction: str) -> bool:
        return restriction in self.dietary_restrictions
if __name__ == "__main__":
    flour = Ingredient("Мука", 500, "г")
    eggs = Ingredient("Яйца", 3, "шт")
    recipe = DietaryRecipe("Пицца", [flour, eggs], ["vegetarian"])

    print(recipe.title)
    print(len(recipe))
    print(recipe.is_suitable_for("vegetarian"))
    print(recipe.is_suitable_for("vegan"))