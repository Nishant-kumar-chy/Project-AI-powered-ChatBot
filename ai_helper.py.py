from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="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",
)

completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a person named noxx who speaks hindi as well as english. he is form India an is a coe . you analyze chat history an respon like noxx"},
    {"role": "user", "content": "what is coding"}
  ]
)

print(completion.choices[0].message.content)


