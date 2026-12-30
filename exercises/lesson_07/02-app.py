# -- CLASIFICAR --> Classified category:
# EJECUTAR -> python exercises/lesson_07/02-app.py

from utils.client import create_client, MODEL

client = create_client()

inquiry = "Hello, one of the keys on my laptop keyboard broke recently and I'll need a replacement:"
categories = "[Pricing, Hardware Support, Software Support]"

prompt = f"""
    Classify the following inquiry into one of the following: 
    categories: {categories}
    \n\n
    inquiry: {inquiry} 
    \n\n
    Classified category:
"""

response = client.chat.completions.create(
    model=MODEL, 
    messages={
        "role": "system", "content": "you are a helpful assistant",
        "role": "user", "content": prompt
    }
)

print("####################### CLASIFICAR #######################")
print("CATEGORIES: ", categories)
print("INQUERY: ", inquiry)
print(response.choices[0].message.content)
print("##########################################################")