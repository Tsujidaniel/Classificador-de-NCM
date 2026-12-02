import os
from dotenv import load_dotenv
from openai import OpenAI

# Cliente apontando para o Ollama local (não precisa de chave nem do .env)
openai = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

sys = ''' Você é especialista em classificação fiscal brasileira. Responda apenas com o NCM sugerido e uma justificativa de uma linha.'''
user_input = input("Escreva abaixo os materiais/insumo que compõe o produto final: \n")

conteudo = [{"role": "system", "content": sys},
            {"role": "user", "content": user_input}
]

response = openai.chat.completions.create(
    model="gemma4:26b",
    messages=conteudo
)   

print(response.choices[0].message.content)