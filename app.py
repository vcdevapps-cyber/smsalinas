import streamlit as st
import instaloader
import pandas as pd
from datetime import datetime

# --- Configuração de App Nativo ---
st.set_page_config(page_title="Obs. Salinas", layout="wide", initial_sidebar_state="collapsed")

# --- Proteção de Acesso ---
# Para seu uso exclusivo, Sérgio.
SENHA_ACESSO = "salinas1969" # Você pode alterar esta senha

st.title("🏛️ Observatório Salinas")
st.caption("Ferramenta de Pesquisa Histórica e Econômica - Sérgio")

senha = st.text_input("Chave de Acesso:", type="password")

if senha == SENHA_ACESSO:
    st.success("Acesso autorizado, Professor.")
    
    # Canais de Coleta
    alvos = ["mercadaosupermercadosalinas", "supermercadomixprime"]
    
    if st.button("🚀 Atualizar Dados de Campo", type="primary"):
        L = instaloader.Instaloader()
        dados = []
        
        with st.spinner("Coletando registros digitais..."):
            for username in alvos:
                try:
                    profile = instaloader.Profile.from_username(L.context, username)
                    posts = profile.get_posts()
                    
                    for i, post in enumerate(posts):
                        if i >= 3: break # Coleta os 3 últimos de cada
                        dados.append({
                            "Mercado": username,
                            "Data": post.date.strftime("%d/%m/%Y"),
                            "Legenda": post.caption[:100] + "..." if post.caption else "",
                            "Link": f"https://www.instagram.com/p/{post.shortcode}/",
                            "Img": post.url
                        })
                except Exception as e:
                    st.error(f"Erro em @{username}: {e}")

        if dados:
            df = pd.DataFrame(dados)
            st.dataframe(df[['Mercado', 'Data', 'Legenda']], use_container_width=True)
            
            st.subheader("🖼️ Galeria de Ofertas")
            for _, row in df.iterrows():
                with st.expander(f"Ver post de {row['Mercado']} ({row['Data']})"):
                    st.image(row['Img'], use_container_width=True)
                    st.link_button("Abrir no Instagram para ver Preço", row['Link'])
else:
    st.warning("Aguardando chave de acesso para iniciar a hemeroteca digital.")