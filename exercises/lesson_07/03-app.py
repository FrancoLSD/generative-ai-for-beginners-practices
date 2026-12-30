# -- CREAR NUEVOS NOMBRES DE PRODUCTO
# EJECUTAR -> python exercises/lesson_07/03-app.py

from utils.client import create_client, MODEL

client = create_client()

prompt = """
    Product description: A home milkshake maker
    \n
    Seed words: fast, healthy, compact.
    \n
    Product names: HomeShaker, Fit Shaker, QuickShake, Shake Maker
"""

response = client.chat.completions.create(
    model=MODEL, 
    messages={
        "role": "system", "content": "you are a helpful assistant",
        "role": "user", "content": prompt
    },
    temperature=1,
)

print("####################### CREAR NOMBRES DE PRODUCTO #######################")
print(response.choices[0].message.content)
print("##########################################################")