import streamlit as st
import os
import base64

# =====================================================
# CONFIGURACIÓN
# =====================================================
st.set_page_config(
    page_title="Abecedario Lengua de Señas",
    layout="wide"
)

# =====================================================
# ESTILOS
# =====================================================
st.markdown("""
<style>
.title {
    font-size: 3rem;
    text-align: center;
    color: #00ffff;
    text-shadow: 0 0 20px #00ffff;
}

.subtitle {
    text-align: center;
    margin-bottom: 25px;
    color: #ddd;
}

.letter-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
}

.letter-img {
    border-radius: 14px;
    box-shadow: 0 0 10px rgba(0,255,255,0.6);
}

.output {
    background: #111;
    padding: 12px;
    border-radius: 8px;
    font-family: monospace;
    white-space: pre-wrap;
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# ESTADO
# =====================================================
if "texto" not in st.session_state:
    st.session_state.texto = ""

def agregar(valor):
    st.session_state.texto += valor

def agregar_espacio():
    st.session_state.texto += " "

def limpiar():
    st.session_state.texto = ""

# =====================================================
# CARGA DE IMÁGENES
# =====================================================
def cargar_abecedario(folder="img"):
    letras = {}
    for file in sorted(os.listdir(folder)):
        if file.endswith(".png"):
            letra = file[0].lower()
            with open(os.path.join(folder, file), "rb") as f:
                letras[letra] = base64.b64encode(f.read()).decode()
    return letras

abecedario = cargar_abecedario()

# =====================================================
# UI
# =====================================================
st.markdown('<div class="title">🔤 Abecedario en Lengua de Señas</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Haz clic en letras o en espacio para formar texto.</div>', unsafe_allow_html=True)

# =====================================================
# LETRAS
# =====================================================
cols = st.columns(6)

for i, letra in enumerate(abecedario):
    col = cols[i % 6]
    with col:
        st.image(
            f"data:image/png;base64,{abecedario[letra]}",
            width=110
        )

        if st.button(letra.upper(), key=f"btn_{letra}", use_container_width=True):
            agregar(letra)

# =====================================================
# TEXTO FORMADO
# =====================================================
st.markdown("## ✍️ Texto formado")

st.markdown(
    f'<div class="output">{st.session_state.texto}</div>',
    unsafe_allow_html=True
)

# =====================================================
# CONTROLES
# =====================================================
c1, c2 = st.columns(2)

with c1:
    if st.button("Espacio"):
        agregar_espacio()

with c2:
    if st.button("🧹 Limpiar texto"):
        limpiar()

# =====================================================
# NOTA ACADÉMICA
# =====================================================
st.markdown("---")
st.markdown(
    "📘 *Cada clic en «Espacio» agrega un carácter de espacio real, invisible, "
    "permitiendo construir palabras y frases con fidelidad textual.*"
)