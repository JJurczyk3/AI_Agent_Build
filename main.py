import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError
from config import *
from call_function import available_functions, call_function
from sys import exit


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY not found in environment variables. Please set it in the .env file."
    )

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
    except ClientError as e:
        print(f"API error: {e}")
        raise

    candidates = response.candidates
    if candidates:
        for idx in range(len(candidates)):
            messages.append(candidates[idx].content)
    else:
        raise Exception("Error: No candidates in response")

    if args.verbose:
        if getattr(response, "usage_metadata", None):
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        else:
            print("Usage metadata not available.")

    function_results = []
    if response.function_calls is not None:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, verbose=args.verbose)
            if function_call_result.parts == []:
                raise Exception("Error: function call result is empty")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Error: function call result is None")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Error: function call response is None")
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

    else:
        print(f"Response: {response.text}")
        break

    messages.append(types.Content(role="user", parts=function_results))

    if idx == 19:
        print("Reached maximum number of iterations (20). The model did not arrive at a final response. Exiting.")
        exit(1)