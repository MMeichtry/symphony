import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI, responses

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

def generate_content(client: OpenAI, messages):
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )


def main():
    if api_key == None:
        raise RuntimeError('API Key is not set')

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role":"user","content": args.user_prompt},
    ]

    print(messages)

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    response = generate_content(client, messages)

    if response.usage == None:
         raise RuntimeError("There is no Response Usage")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")



    print(response.choices[0].message.content)
    #print("Hello from aiagent!")


if __name__ == "__main__":
    main()
