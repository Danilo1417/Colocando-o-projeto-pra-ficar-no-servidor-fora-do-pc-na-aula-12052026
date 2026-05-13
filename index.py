import streamlit as st
import random


#sidebar
st.sidebar.title("Menu")

pagina = st.sidebar.selectbox(
    "Escolha uma página",
    ["Home", "Gráfico"]
)

if pagina == "Home":
    st.title("Bem-vindo à Home!")
    st.write("Esta é a página inicial do aplicativo Streamlit.")
    st.write("Aqui você pode adicionar conteúdo, imagens, ou qualquer coisa que desejar.")
    
    #input
    nome = st.text_input("Digite seu nome:")
    
    #selectbox
    curso = st.selectbox("Selecione seu curso:", ["Python", "Data Science", "Machine Learning"])

    #slider    
    nota = st.slider("Selecione sua nota:", 0, 100, 50)
    
    #checkbox
    mostrar = st.checkbox("Mostrar mensagem")
    if mostrar:
        st.success("Checkbox marcado")
        
        #botão
    if st.button("enviar"):
        st.write(f"Nome: {nome}")
        st.write(f"Curso: {curso}")
        st.write(f"Nota: {nota}")  
        
    st.subheader("Colunas")  
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("Informações coluna 1")
        
    with col2:
        st.warning("Informações coluna 2")
        
elif pagina == "Gráfico":
    st.title("Página de Gráfico")
    valores = []
    for i in range(5):
        valores.append(random.randint(1, 100))
        
    st.bar_chart(valores)