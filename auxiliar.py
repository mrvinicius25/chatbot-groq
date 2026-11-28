from dotenv import load_dotenv

load_dotenv()

import os 
 
api_key = os.getenv("OPENAI_API_KEY")

from openai import OpenAI

cliente = OpenAI(api_key= api_key)

print(api_key)

'''

for mensagem in st.session_state.mensagens:
    st.write(mensagem)


import requests as rq
ulr = "https://api.openai.com/v1/chat/completions"
header = {
    "Authorization": "Bearer CHAVE",
    "Content-Type": "application/json"
}
body = {
    "model": "gpt-4o",
    "messages":[{
        "role":"user",
        "content":mensagem_usuario
    }
    ]
}

resposta = rq.post(
    ulr, 
    headers= header, 
    json= body
)

print(resposta.json())

'''
