class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        """
        starting from our initial supplies, which recipes can we eventually reach by following the dependency chains?
        """
        adj = defaultdict(list)
        recipe_indegree = defaultdict()
        
        for recipe, recipe_ingredients in zip(recipes, ingredients):
            for ingredient in recipe_ingredients:
                adj[ingredient].append(recipe)
            recipe_indegree[recipe] = len(recipe_ingredients)
        available_items = supplies.copy()
        makeable = []
        
        for curr in available_items:
            for dependent_recipe in adj[curr]:
                recipe_indegree[dependent_recipe] -= 1

                if recipe_indegree[dependent_recipe] == 0:
                    makeable.append(dependent_recipe)
                    available_items.append(dependent_recipe)
        return makeable