from click import style
import streamlit as st
from groq import Groq



from prompt import SYSTEM_PROMPT


#style fundo


#CONFIG 
st.set_page_config(page_title="Jarvis 🤖")
st.title("Jarvis 🤖")


st.markdown("""
### Olá, Doutora Ge! 💙

Eu sou **Jarvis**, ajudante virtual do seu namorado Raul.

Já nos conhecemos, te conheço como princesa 👑  
Estou aqui para ajudar com o que você precisar — estudos, pesquisas ou qualquer outra coisa.

Posso responder perguntas, fornecer informações e até ajudar com tarefas acadêmicas.

**O que você gostaria de saber ou fazer hoje?**
""")


st.sidebar.markdown("""
### Sobre o Jarvis 💻
""")

st.sidebar.markdown("""
**Jarvis** é um assistente virtual desenvolvido para ajudar a Doutora Ge com suas necessidades acadêmicas e pessoais. Ele é capaz de responder perguntas, fornecer informações e auxiliar em diversas tarefas.
""")

st.sidebar.markdown("____")

# SIDEBAR 

st.markdown (
    """
    <style>
    [data-testid="stSidebar"] {
        background-color: #6A5ACD;

    }
    /* títulos */
section[data-testid="stSidebar"] h1, 
section[data-testid="stSidebar"] h2, 
section[data-testid="stSidebar"] h3 {
    color: white !important;
}

/* texto geral */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] div {
    color: white !important;
}

<style>
    """,
    unsafe_allow_html=True
)



st.sidebar.page_link("https://console.groq.com/keys", icon="🔑", label="Crie sua API Key")
api_key = st.sidebar.text_input("Digite sua API Key:", type="password")


st.sidebar.image("assets/stitch.png", width=250)


if not api_key:
    st.warning("Digite sua API Key para continuar")
    st.stop()

client = Groq(api_key=api_key)



# MEMÓRIA 
if "messages" not in st.session_state:
    st.session_state.messages = []

# MOSTRAR HISTÓRICO 
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        

#  INPUT 
user_input = st.chat_input("Digite sua mensagem...")

#ENVIO 
if user_input:
    # salva usuário
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # mostra usuário
    with st.chat_message("user"):
        st.markdown(user_input)

    # resposta IA
    with st.chat_message("assistant"):
        placeholder = st.empty()
        resposta = ""

    
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *st.session_state.messages
        ]

        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            stream=True
        )

        for chunk in completion:
            conteudo = chunk.choices[0].delta.content or ""
            resposta += conteudo
            placeholder.markdown(resposta + " ▌")

        placeholder.markdown(resposta)

    # salva resposta
    st.session_state.messages.append({
        "role": "assistant",
        "content": resposta
    })