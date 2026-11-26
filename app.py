import pandas as pd

url = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data.csv'

url_2 = 'https://raw.githubusercontent.com/alura-cursos/Pandas/main/superstore_data_ponto_virgula.csv'

dados_selecao = pd.read_csv(url, usecols=[0,1,4])

print(dados_selecao)

dados_selecao.to_csv("Dados_mercado.csv", index= False)