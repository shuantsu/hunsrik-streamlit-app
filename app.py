import streamlit as st
from openai import OpenAI
import json
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Hunsrik Matrix Loader", layout="wide")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# --- CSS PARA DESTAQUE SINCRONIZADO ---
st.markdown("""
<style>
    .sentence-box {
        padding: 10px;
        margin-bottom: 5px;
        border-radius: 5px;
        border: 1px solid transparent;
        transition: all 0.3s ease;
        line-height: 1.6;
    }
    /* Quando passar o mouse em qualquer elemento com a mesma classe de grupo */
    .group-0:hover, .group-1:hover, .group-2:hover, .group-3:hover, 
    .group-4:hover, .group-5:hover, .group-6:hover, .group-7:hover {
        background-color: #2e3136;
        border: 1px solid #ff4b4b;
        cursor: pointer;
    }
</style>
""", unsafe_allow_html=True)

if "cartucho_conhecimento" not in st.session_state:
    st.session_state.cartucho_conhecimento = None

def gerar_cartucho_matrix(texto_bruto):
    prompt_expert = f"""
    Você é um linguista especialista em Hunsrik.
    Analise o texto: "{texto_bruto}"

    TAREFAS:
    1. Divida o texto original em frases e forneça a tradução correspondente para cada uma.
    2. Mapeie 100% das palavras, separando comuns de raras.
    3. Forneça etimologia profunda para termos raros/idiomatismos.

    SAÍDA: JSON estrito com esta estrutura:
    {{
      "segmentos": [
        {{"original": "frase em hunsrik", "traduzida": "frase em português"}}
      ],
      "traducao_master": "texto completo em PT-BR",
      "inventario": [
        {{
          "termo": "...",
          "tipo": "comum/raro/idiomatismo",
          "traducao": "...",
          "etimologia_profunda": "...",
          "gramatica": "..."
        }}
      ]
    }}
    """
    
    response = client.chat.completions.create(
        model="google/gemini-3-flash-preview", 
        messages=[{"role": "user", "content": prompt_expert}],
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)

# --- INTERFACE ---
st.title("🔌 Matrix Cartridge: Sincronização de Frases")

input_text = st.text_area("Insira o texto original para processamento:", height=150)

if st.button("🚀 Gerar Cartucho de Conhecimento"):
    with st.status("Injetando conhecimento...", expanded=True) as status:
        st.write("Mapeando frases e etimologia...")
        cartucho = gerar_cartucho_matrix(input_text)
        st.session_state.cartucho_conhecimento = cartucho
        status.update(label="Conhecimento Instalado!", state="complete")

if st.session_state.cartucho_conhecimento:
    cart = st.session_state.cartucho_conhecimento
    
    # Download do Cartucho
    st.download_button(
        label="💾 Baixar Cartucho (JSON)",
        data=json.dumps(cart, indent=2),
        file_name="cartucho_hunsrik.json",
        mime="application/json"
    )

    st.divider()

    # --- SEÇÃO DE FRASES SINCRONIZADAS ---
    st.subheader("🎯 Leitura Sincronizada (Passe o mouse)")
    
    col_orig, col_trad = st.columns(2)
    
    if "segmentos" in cart:
        for idx, seg in enumerate(cart["segmentos"]):
            # Criamos um identificador de grupo para o CSS (ex: group-0)
            group_class = f"group-{idx}"
            
            with col_orig:
                st.markdown(f'<div class="sentence-box {group_class}">{seg["original"]}</div>', unsafe_allow_html=True)
            
            with col_trad:
                st.markdown(f'<div class="sentence-box {group_class}">{seg["traduzida"]}</div>', unsafe_allow_html=True)

    st.divider()

    col_inv, col_info = st.columns([2, 1])

    with col_inv:
        st.subheader("🧩 Inventário de Estudo")
        tipo_filtro = st.multiselect("Filtrar por tipo:", ["comum", "raro", "idiomatismo", "expressao_influencia_externa"], default=["raro", "idiomatismo"])
        
        for item in cart['inventario']:
            if item.get('tipo') in tipo_filtro:
                with st.expander(f"{item['termo']} ({item.get('tipo', 'N/A')})"):
                    st.write(f"**Tradução:** {item['traducao']}")
                    st.write(f"**Etimologia:** {item['etimologia_profunda']}")
                    st.caption(f"Gramática: {item['gramatica']}")

    with col_info:
        st.subheader("📊 Estatísticas")
        st.metric("Frases Mapeadas", len(cart.get("segmentos", [])))
        st.metric("Total de Termos", len(cart['inventario']))