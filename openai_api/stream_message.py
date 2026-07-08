import os
from openai import OpenAI

client = OpenAI(
    api_key= os.getenv('open_api_key')
)

stream = client.responses.create(
    model="gpt-4.1-mini-2025-04-14",
    input=[
        {
            "role": "user",
            "content": "Resuma com no máximo 20 palavras o que é uma API rest",
        },
    ],
    stream=True,
)

for event in stream:
    if event.type == "response.output_text.delta" and hasattr(event, 'delta'):
        # Imprime o texto sem pular linha e força a atualização do terminal
        print(event.delta, end="", flush=True)

# Apenas para pular uma linha ao finalizar a resposta
print()