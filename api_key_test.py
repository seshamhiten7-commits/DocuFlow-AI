from dotenv import load_dotenv
from openai import OpenAI

load_dotenv() 
openai = OpenAI()

if load_dotenv():
    print("API is set successfully")
else:
    print("Set API key")

messages = [{"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": "Explain about Tansformers in one sentence."}]

response = openai.chat.completions.create(
    model = "gpt-4.1-mini",
    messages = messages
)

result = response.choices[0].message.content
print(result)