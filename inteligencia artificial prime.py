import streamlit as st
import ollama

# ==================================
# CONFIGURAÇÃO
# ==================================

st.set_page_config(
    page_title="Bumblebee AI",
    page_icon="🤖",
    layout="centered"
)

MODELO = "qwen3.5:0.8b"

st.title("🤖 Bumblebee AI")
st.caption("Sua inteligência artificial local")
st.divider()

# ==================================
# HISTÓRICO
# ==================================

if "historico" not in st.session_state:
    st.session_state["historico"] = []

# ==================================
# EXIBIR MENSAGENS
# ==================================

for mensagem in st.session_state["historico"]:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

# ==================================
# FUNÇÃO DE RESPOSTA
# ==================================

def gerar_resposta(pergunta):

    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é o Bumblebee AI. "
                "Responda em português do Brasil. "
                "Seja educado, inteligente e útil. "
                "Responda de maneira clara."
            )
        }
    ]

    mensagens.extend(st.session_state["historico"])

    texto_completo = ""

    fluxo = ollama.chat(
        model=MODELO,
        messages=mensagens,
        stream=True
    )

    for parte in fluxo:

        conteudo = parte.get("message", {}).get(
            "content", ""
        )

        if conteudo:
            texto_completo += conteudo
            yield texto_completo

# ==================================
# CHAT
# ==================================

pergunta = st.chat_input(
    "Converse com o Bumblebee..."
)

if pergunta:

    st.session_state["historico"].append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):

        resposta_area = st.empty()
        texto_final = ""

        try:

            with st.spinner("Bumblebee está pensando..."):

                for texto in gerar_resposta(pergunta):
                    texto_final = texto

                    resposta_area.markdown(
                        texto_final + "▌"
                    )

            if texto_final.strip():

                resposta_area.markdown(texto_final)

                st.session_state["historico"].append({
                    "role": "assistant",
                    "content": texto_final
                })

            else:
                resposta_area.warning(
                    "O Ollama não retornou nenhum texto."
                )

        except Exception as erro:

            st.error("Erro ao conectar com o Bumblebee.")

            st.code(str(erro))

            st.info(
                "Confira se o Ollama está aberto "
                "e se o modelo está instalado."
            )

# ==================================
# LIMPAR CONVERSA
# ==================================

st.divider()

if st.button("🗑️ Limpar conversa"):

    st.session_state["historico"] = []

    st.rerun()

# ==================================
# RODAPÉ
# ==================================

st.caption(
    "🤖 Bumblebee AI | Python + Streamlit + Ollama"
)