# titulo
# input do chat
# a cada mensagem enviada:
# mostrar a mesnagem que o usuário enviou no chat
# enviar essa mensagem para a IA responder
# aparecer na tela a resposta da IAQ

import streamlit as st
from chat import enviar_mensagem

st.title("Meu Chatbot")

if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

for mensagem in st.session_state["lista_mensagens"]:
    with st.chat_message(mensagem["role"]):
        st.write(mensagem["content"])

mensagens = st.chat_input("Digite sue pergunta")

if mensagens:
    mensagem_usuario = {
        "role": "user",
        "content": mensagens 
    }
    st.session_state["lista_mensagens"].append(mensagem_usuario)
    try: 
        with st.spinner("Pensando..."):
            resposta = enviar_mensagem(st.session_state["lista_mensagens"])
    except Exception as erro:
            st.error("Não foi possível obter uma resposta da IA.")
    mensagem_ia = {
        "role":"assistant",
        "content": resposta.choices[0].message.content
    }
    st.session_state["lista_mensagens"].append(mensagem_ia)
    print(resposta.choices[0].message.content)

resposta_completa = ""
placeholder = st.empty()
for chunk in resposta:
    if chunk.choices[0].delta.content or "":
        texto = chunk.choices[0].delta.content
        resposta_completa += texto
        placeholder.write(resposta_completa)