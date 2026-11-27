from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
openai = OpenAI()
MODEL = "gpt-4.1-mini"


def ask_llm(system_prompt, user_prompt, json_mode=False):
    options = {}
    if json_mode:
        options["response_format"] = {"type": "json_object"}

    response = openai.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0, 
        **options,
    )
    return response.choices[0].message.content  
