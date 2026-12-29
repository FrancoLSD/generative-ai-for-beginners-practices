# -- EXERCISE --> CREATE A RECIPE GENERATOR

import os
from utils.client import create_client, MODEL

deployment_name = "EXERCISE 06"

client = create_client()

no_recipes = input("No of recipes (for example, 5): ")

ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"

# make a request using the Responses API
response = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])

# print response
print(response.choices[0].message.content)

old_prompt_result = response.choices[0].message.content
prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."
new_prompt = f"{old_prompt_result} {prompt}"

response = client.chat.completions.create(model=MODEL, messages={"role": "user", "content": new_prompt}, temperature=0.5, max_completion_tokens=1200)
print("SHOPPING LIST:\n", response.choices[0].message.content)