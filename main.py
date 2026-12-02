import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
api_key = os.getenv('OPEN_AI_KEY')
openai = OpenAI()

class_system = ''' Você é especialista em classificação fiscal brasileira. Responda apenas com o NCM sugerido e uma justificativa de uma linha.'''
user_input = input("Escreva abaixo os materiais/insumo que compõe o produto final: \n")

message = [{"role": "system", "content": class_system},
        {"role": "user", "content": user_input}]

resposta = openai.chat.completions.create(
    model="gpt-5.4-mini",
    messages=message
)
print(resposta.choices[0].message.content)