### --- Crea un «compañero de estudio». Esta aplicación debería poder responder preguntas sobre un tema, 
### -- por ejemplo, Python. Podrías usar prompts como «¿Qué es cierto tema de Python?» o un prompt que diga: 
### -- «Muéstrame código sobre cierto tema», etc.

# EJECUTAR -> python exercises/lesson_06/03-app.py

from utils.client import create_client, MODEL

client = create_client()

question = input("HAZ TU PREGUNTA SOBRE PYTHON: ")
prompt = f"IMAGIN YOU ARE A SENIOR ABOUT THE PROGRAMMING LANGUAGE PYTHON, explains in a simple and concise way, RESOLVE THIS QUESTION: {question}"

response = client.chat.completions.create(model=MODEL, temperature=1, messages={"role": "user", "content": prompt})

print(response.choices[0].message.content)