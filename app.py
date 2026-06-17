import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
import os

st.set_page_config(page_title="Controle de Gastos", page_icon="💰", layout="wide")

ARQUIVO = "gastos.csv"
COLUNAS = ["Data", "Tipo", "Categoria", "Descrição", "Valor"]

if not os.path.exists(ARQUIVO):
    pd.DataFrame(columns=COLUNAS).to_csv(ARQUIVO, index=False)

st.title("💰 Controle de Gastos Online")
st.write("Adicione receitas, despesas e acompanhe seu dinheiro em tempo real.")

with st.form("formulario"):
    col1, col2, col3 = st.columns(3)

    data = col1.date_input("Data", date.today())
    tipo = col2.selectbox("Tipo", ["Receita", "Despesa"])
    categoria = col3.selectbox("Categoria", ["Salário", "Mercado", "Transporte", "Lazer", "Contas", "Investimentos", "Outros"])

    descricao = st.text_input("Descrição")
    valor = st.number_input("Valor R$", min_value=0.0, step=1.0)

    salvar = st.form_submit_button("Salvar")

if salvar:
    novo = pd.DataFrame([[data, tipo, categoria, descricao, valor]], columns=COLUNAS)
    novo.to_csv(ARQUIVO, mode="a", header=False, index=False)
    st.success("Registro salvo com sucesso!")

df = pd.read_csv(ARQUIVO)

if df.empty:
    st.warning("Ainda não há dados cadastrados.")
else:
    df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce")

    receitas = df[df["Tipo"] == "Receita"]["Valor"].sum()
    despesas = df[df["Tipo"] == "Despesa"]["Valor"].sum()
    saldo = receitas - despesas

    col1, col2, col3 = st.columns(3)
    col1.metric("Receitas", f"R$ {receitas:.2f}")
    col2.metric("Despesas", f"R$ {despesas:.2f}")
    col3.metric("Saldo", f"R$ {saldo:.2f}")

    st.subheader("📋 Movimentações")
    st.dataframe(df, use_container_width=True)

    despesas_df = df[df["Tipo"] == "Despesa"]

    if not despesas_df.empty:
        grafico = px.pie(despesas_df, values="Valor", names="Categoria", title="Gastos por Categoria")
        st.plotly_chart(grafico, use_container_width=True)