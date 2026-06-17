col1,col2,col3 = st.columns(3)

col1.metric(
    "Receitas",
    f"R$ {receitas:,.2f}"
)

col2.metric(
    "Despesas",
    f"R$ {despesas['Valor'].sum():,.2f}"
)

col3.metric(
    "Saldo",
    f"R$ {saldo:,.2f}"
)