import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import availabale_functions,call_function

def generate_content(client,messages):
    response = client.chat.completions.create(model="openrouter/free", messages=messages,tools = availabale_functions)#temperature=0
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
for _ in range(20):
    response = generate_content(client,messages)
    message = response.choices[0].message
    messages.append(message)


    if args.verbose :
        print(f'User prompt: {messages[0]['content']}')
        print(f'Prompt tokens:{response.usage.prompt_tokens}')
        print(f'Response tokens:{response.usage.completion_tokens}')
        print('Response:')
        
    if message.tool_calls :
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call,args.verbose)
            messages.append(result_message)

            if not result_message['content']:
                raise Exception('content of calling function is empty.')
            if args.verbose :
                print(f"-> {result_message['content']}")

    elif message.tool_calls is None:
        print(message.content)
        break
print("you've reached your loop limit and model dosent reached an end.")
exit(1)

