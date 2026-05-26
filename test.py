from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

messages=[
        {'role': 'system', 'content': 'Sen yardımcı bir asistansın.'}
    ]
    
while True:
    kullanici = input('Sen: ')

    if kullanici == 'quit':
        break
            
    messages.append({'role': 'user', 'content': kullanici})

    response = client.chat.completions.create(
        model= 'gpt-4o-mini',
        messages=messages
    )

    cevap = response.choices[0].message.content
    print(f'Asistan: {cevap}')

    messages.append({'role': 'assistant', 'content' : cevap})

