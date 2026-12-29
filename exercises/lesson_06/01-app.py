import os

from utils.client import create_client, MODEL

deployment_name = "EXERCISE 06"

client = create_client()

# add your completion code
prompt = "Complete the following: Once upon a time there was a"

# make a request using the Responses API
response = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])

# print response
print(response.choices[0].message.content)