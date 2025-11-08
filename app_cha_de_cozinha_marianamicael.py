import streamlit as st
import json
import os

st.set_page_config(
    page_title="Chá de Cozinha - Mariana & Micael 💍",
    page_icon="💒",
    layout="centered"
)

ARQUIVO_DADOS = "presentes_salvos.json"
IMAGEM_CASAL = "foto_casal.jpg"  # coloque o nome da sua imagem aqui

# --------------------------
# Lista de Presentes
# --------------------------
presentes = [
    "Air fryer",
    "Bacia e Balde",
    "Batedeira",
    "Cesto de Roupa Grande",
    "Chaleira Elétrica",
    "Kit de Colheres de Silicone Grande",
    "Conjunto de Sobremesa",
    "Cuscuzeira",
    "Escorredor de Louça Inox",
    "Edredom",
    "Faca para carne",
    "Faqueiro",
    "Ferro de Passar",
    "Formas para bolo",
    "Garrafa de Café",
    "Conjunto de Leiteira",
    "Liquidificador",
    "Lixeira/Pá/ Vassoura",
    "Microondas",
    "Jarra de Suco",
    "Jogo de Pratos",
    "Jogo de Copo",
    "Jogo de Xícaras",
    "Jogo de Toalhas de banho",
    "Jogo de Panelas",
    "Jogo de Mantimentos",
    "Jogo de Lençol Casal 2",
    "Porta temperos",
    "Panela de Pressão 3 L",
    "Kit de Potes Hermético",
    "Sanduicheira",
    "Travessas/Refratários 1",
    "Tapete",
    "Geladeira (extra)",
    "Tanquinho (extra)",
    "Fogão (extra)"
]

# --------------------------
# Funções
# --------------------------
def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {p: "" for p in presentes}

def salvar_dados(dados):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

# --------------------------
# Estilo Visual
# --------------------------
st.markdown("""
<style>
body {
    background-color: #fffaf7;
    background-image: url('https://i.imgur.com/7PwNfQa.png');
    background-size: cover;
    background-position: center;
    font-family: 'Georgia', serif;
}
div[data-testid="stAppViewContainer"] {
    background: rgba(255, 255, 255, 0.93);
    border-radius: 25px;
    padding: 2rem;
    box-shadow: 0 0 25px rgba(210, 180, 140, 0.4);
}
h1, h2, h3 {
    color: #a67c52;
    text-align: center;
}
hr {
    border: 1px solid #d4af37;
}
div.stButton > button {
    background-color: #d4af37;
    color: white;
    border-radius: 10px;
    border: none;
    font-size: 16px;
    padding: 8px 20px;
}
div.stButton > button:hover {
    background-color: #b38f2e;
}
p, label, span, input {
    font-family: 'Georgia', serif;
    color: #5a4633;
}
</style>
""", unsafe_allow_html=True)

# --------------------------
# Capa
# --------------------------
if os.path.exists(IMAGEM_CASAL):
    st.image(IMAGEM_CASAL, caption="💍 Mariana & Micael - Chá de Cozinha 💐", use_container_width=True)

st.markdown("<h1>💒 Chá de Cozinha de Mariana & Micael 💍</h1>", unsafe_allow_html=True)
st.markdown("<h3>Com carinho, escolha o presente que deseja abençoar o novo lar ✨</h3>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# --------------------------
# Lista de Presentes
# --------------------------
dados = carregar_dados()

st.info("📝 Escolha o presente e digite seu nome. Assim que confirmar, o presente ficará reservado e salvo permanentemente.")

for presente in presentes:
    nome_atual = dados.get(presente, "")
    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown(f"🎁 <b>{presente}</b>", unsafe_allow_html=True)
    with col2:
        if nome_atual:
            st.text_input("Reservado por:", nome_atual, disabled=True, key=presente)
        else:
            nome = st.text_input("Seu nome:", key=presente)
            if nome:
                dados[presente] = nome
                salvar_dados(dados)
                st.success(f"Presente '{presente}' reservado por {nome}! 🎉")

st.markdown("<hr>", unsafe_allow_html=True)

# --------------------------
# Mensagem Bíblica Final
# --------------------------
st.markdown(
    """
    <div style="text-align:center; color:#5a4633; background-color:#fff9f0; 
    border: 2px solid #d4af37; border-radius:15px; padding:15px; margin-top:20px;">
        <h3>🌷 Mensagem Inspirada em Provérbios 3:27 🌷</h3>
        <p><em>“Não deixes de fazer o bem a quem o merece, estando em tuas mãos a capacidade de fazê-lo.”</em></p>
        <p>💖 Que cada presente represente amor, cuidado e bênção sobre o novo lar de Mariana e Micael.</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.caption("💌 Desenvolvido com carinho para o Chá de Cozinha de Mariana & Micael 💍")
