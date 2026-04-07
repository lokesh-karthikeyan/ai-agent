import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.prompts import system_prompt
from functions.call_function import available_functions, call_function

def generate_response(client, messages):
    return client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        ),
    )

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for i in range(5):
        response = generate_response(client, messages)

        if response.candidates and len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata and args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls is not None:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)

                if not function_call_result.parts:
                    raise Exception("No function to call")

                if function_call_result.parts[0].function_response is None:
                    raise Exception("No function response")

                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("No response from the func response")

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

                messages.append(function_call_result)

            continue

        if response.text:
            print(response.text)
            break

        print("No text output from model.")
        break
    else:
        print("No response even after maximum iterations")
        sys.exit(1)

if __name__ == "__main__":
    main()
