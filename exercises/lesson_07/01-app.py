# -- RESUMIR UN TEXTO-> tl;dr
# EJECUTAR -> python exercises/lesson_07/01-app.py

from utils.client import create_client, MODEL

client = create_client()

prompt = "Recent work has demonstrated substantial gains on many NLP tasks and benchmarks by pre-training on a large corpus of text followed by fine-tuning on a specific task. While typically task-agnostic in architecture, this method still requires task-specific fine-tuning datasets of thousands or tens of thousands of examples. By contrast, humans can generally perform a new language task from only a few examples or from simple instructions - something that current NLP systems still largely struggle to do. Here we show that scaling up language models greatly improves task-agnostic, few-shot performance, sometimes even reaching competitiveness with prior state-of-the-art fine-tuning approaches.\n\ntl;dr"

response = client.chat.completions.create(model=MODEL, messages={"role": "user", "content": prompt})

print("#######################################")
print("RESUMEN")
print(response.choices[0].message.content)
print("#######################################")