import os
from openai import OpenAI

client = OpenAI(
    api_key= os.getenv('open_api_key')
)

response = client.responses.create(
    model="gpt-4.1-mini-2025-04-14",
    input=[
        {
            "role": "user",
            "content": "Quantos títulos mundiais o São Paulo tem?"
        }
    ]
)

print("Retorno da API:")
print(response.output_text)

print("Retorno da API COMPLETO:")
print(response)