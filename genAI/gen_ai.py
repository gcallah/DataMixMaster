"""
Our interface to an AI chat backend.
"""
import os

import openai

API_KEY = os.getenv('OPENAI_KEY')
openai.api_key = API_KEY
OUR_MODEL = 'gpt-3.5-turbo'


def get_report(prompt):
    print(f'{API_KEY=}')
    messages = [{"role": "user", "content": prompt}]
    response = openai.ChatCompletion.create(
        model=OUR_MODEL,
        messages=messages,
        temperature=0, # this is the degree of randomness of the model's output
    )
    return response.choices[0].message["content"]


def main():
    if not API_KEY:
        print('API key missing from env!')
        exit(1)
    else:
        prompt = input('What is your question? ')
        rpt = get_report(prompt)
        print(rpt)


if __name__ == "__main__":
    main()
