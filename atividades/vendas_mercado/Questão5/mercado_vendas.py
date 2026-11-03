import numpy as np

import pandas as pd

pd.set_option("display.width", 200)
df = pd.read_csv("vendas_mercados.csv")

df["Lucro"] = (df["Preco_Unitario"] - df["Custo_Unitario"]) * df["Quantidade"]
df["Faturamento"] = df["Preco_Unitario"] * df["Quantidade"]

lucro = df.groupby("Mercado")["Lucro"].sum().sort_values(ascending=False)
print("\n--- Q1: LUCRO TOTAL POR MERCADO ---")
print(lucro.round(2))
print("Maior lucro:", lucro.idxmax(), "->", round(lucro.max(),2))

pag = df.groupby(["Regiao", "Forma de Pagamento"]). size().unstack(fill_value=0)
print("\n--- Q2: VENDAS POR REGIÃO E FORMA DE PAGAMENTO ---")
print(pag)
print(pag.apply(lambda l: ", ".join(l[l == l.max()].index) + f" ({l.max()})", axis=1))

qtd = df.groupby("Produto")["Quantidde"].sum().sort_values(ascending=False)
print("\n--- Q3: QUANTIDADE VENDIDA POR PRODUTO ---")
print(qtd)
print("Mais vendido:", qtd.idmax(), qtd.max())
print("Menos vendido:", qtd.idxmin(), qtd.min())

preco = df.groupby("Mercado")["preco_Unitario"].mean().sort_values(ascending=False)
print("\n--- Q4: PREÇO UNITARIO MEDIO POR MERCADO ---")
print(preco.round(2))
print("Mais caro:", preco.index[0])
print("Intermediarios:", list(preco.index[1:-1]))
print("Mais barato:", preco.index[-1])

fat = df.groupby("Mercado")["Faturamento"].sum().sort_values(ascending=False)
print("\n--- Q5: FATURAMENTO ---")
print(fat.round(2))
print("Faturamento da rede:", round(df["Faturamento"].sum(), 2))
print("Maior receita:", fat.idxmax(), round(fat.max(), 2))

df["preco_promo"] = np.where(
    df["Quantidade"] >= 10,
    df["Preco_Unitario"] * 0.9,
    df["Preco_Unitario"],
)
df["Faturamento_Promo"] = df["Preco_Promo"] * df["Quantidade"]

print("\n--- Q6: PROMOÇÃO ---")
print("Vendas com desconto:", (df["Quantidade"] >= 10).sum())
print("Novo faturamento total:", round(df["Faturamento_Promo"].sum(), 2))
print("Redução:", round(df["Faturamento"].sum() - df["Faturamento_Promo"].sum(), 2))
