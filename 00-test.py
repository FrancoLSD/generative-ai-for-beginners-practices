from utils.client import create_client, MODEL

from openai import APIStatusError, APITimeoutError

client = create_client()

try:
    response = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": "Di hola en una frase"}])
except APITimeoutError:
    print("The server took to long to respond")
except APIStatusError as e:
    print(e.status_code, e.response.text)
else:
    print(response.choices[0].message.content)
