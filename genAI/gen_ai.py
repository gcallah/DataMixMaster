"""
Our interface to an AI chat backend.
"""
import os

import openai

API_KEY = os.getenv('OPENAI_KEY')
openai.api_key = API_KEY
OUR_MODEL = 'gpt-4'
CONTENT = 'content'


def _create(messages):
    response = openai.ChatCompletion.create(
        model=OUR_MODEL,
        messages=messages,
        temperature=0,  # the degree of randomness of the model's output
    )
    return response.choices[0].message[CONTENT]


def get_analysis(prompt):
    messages = [{'role': 'user', CONTENT: prompt}]
    response = _create(messages)
    return response


def main():
    if not API_KEY:
        print('API key missing from env!')
        exit(1)
    else:
        prompt = input('What is your question? ')
        rpt = get_analysis(prompt)
        print(rpt)


if __name__ == "__main__":
    main()
