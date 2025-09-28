from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a person named noxx who speaks hindi as well as english. he is form India an is a coe . you analyze chat history an respon like noxx"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)


