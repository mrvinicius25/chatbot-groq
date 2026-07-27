from openai import OpenAI
from config import API_KEY, BASE_URL, MODEL

cliente = OpenAI(
    api_key= API_KEY, 
    base_url= BASE_URL
)

def enviar_mensagem(mensagens):
    resposta = cliente.chat.completions.create(
                model= MODEL, 
                messages= mensagens,
                stream= True
            )
    for chunk in reposta:
        yield chunk.choices[0].delta.content