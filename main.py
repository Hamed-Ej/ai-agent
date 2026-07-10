import os
import argparse

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

def generate_content(client,messages):
    response = client.chat.completions.create(model="openrouter/free", messages=messages,)#temperature=0
    if response.usage is None:
        raise RuntimeError('usage object is None.')
    return response


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("API_KEY is not found.")


client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

parser = argparse.ArgumentParser(description='input_msg')
parser.add_argument("user_input",type=str,help="User prompt")
parser.add_argument('--verbose',action='store_true',help="Enable verbose output")
args =parser.parse_args()


messages = [
    {
        "role": "system",
        "content":system_prompt
    },
    {
        "role": "user",
        "content": args.user_input #"Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
    }
]

response = generate_content(client,messages)

if args.verbose :
    print(f'User prompt: {messages[0]['content']}')
    print(f'Prompt tokens:{response.usage.prompt_tokens}')
    print(f'Response tokens:{response.usage.completion_tokens}')
    print('Response:')
print(response.choices[0].message.content)
