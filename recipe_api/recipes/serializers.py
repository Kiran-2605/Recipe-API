from rest_framework import serializers
from .models import Recipe, Ingredient, Category

class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = ['id', 'name']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class RecipeSerializer(serializers.ModelSerializer):
    ingredients = IngredientSerializer(many=True)
    category = CategorySerializer()

    class Meta:
        model = Recipe
        fields = ['id', 'title', 'description', 'cooking_time', 'image', 'created_at', 'user', 'ingredients', 'category']

    def create(self, validated_data):
        ingredients_data = validated_data.pop('ingredients')
        category_data = validated_data.pop('category')
        category, created = Category.objects.get_or_create(**category_data)
        recipe = Recipe.objects.create(category=category, **validated_data)
        for ingredient_data in ingredients_data:
            ingredient, created = Ingredient.objects.get_or_create(**ingredient_data)
            recipe.ingredients.add(ingredient)
        return recipe

    def update(self, instance, validated_data):
        ingredients_data = validated_data.pop('ingredients', None)
        category_data = validated_data.pop('category', None)

        if category_data:
            category, created = Category.objects.get_or_create(**category_data)
            instance.category = category

        instance.title = validated_data.get('title', instance.title)
        instance.description = validated_data.get('description', instance.description)
        instance.cooking_time = validated_data.get('cooking_time', instance.cooking_time)
        instance.image = validated_data.get('image', instance.image)
        instance.save()

        if ingredients_data is not None:
            instance.ingredients.clear()
            for ingredient_data in ingredients_data:
                ingredient, created = Ingredient.objects.get_or_create(**ingredient_data)
                instance.ingredients.add(ingredient)

        return instance