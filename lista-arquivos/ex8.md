Relatório: Utilização da Biblioteca Pandas1.
1. Introdução
 No dia a dia da programação em Python, trabalhar com planilhas e arquivos de texto grandes usando apenas funções básicas como open() e laços for pode deixar o código longo e difícil de manter. A biblioteca Pandas resolve esse problema oferecendo ferramentas prontas para ler, organizar e analisar dados em formato de tabela de maneira muito mais prática.
2. Criando e Lendo Arquivos
Com o Pandas, é possível montar uma tabela a partir de um dicionário do Python ou abrir um arquivo CSV diretamente, sem precisar separar os dados linha por linha.

import pandas as pd
# Criando uma tabela a partir de um dicionário
dados = {
    "codigo": [101, 102, 103, 104],
    "produto": ["Teclado", "Mouse", "Monitor", "Cabo HDMI"],
    "preco": [150.0, 80.0, 950.0, 35.0],
    "estoque": [12, 30, 5, 50]
}

df = pd.DataFrame(dados)
# Salvando e lendo em CSV
df.to_csv("produtos.csv", sep=";", index=False)
tabela = pd.read_csv("produtos.csv", sep=";")


A função pd.DataFrame() organiza os dados em colunas. Já to_csv() salva a tabela em um arquivo (usando index=False para não gravar a numeração das linhas) e read_csv() carrega o arquivo de volta para o programa.


3. Visualizando e Resumindo os Dados
Depois de carregar a tabela, existem comandos rápidos para conferir se os dados vieram certos e ver um resumo numérico.
print(df.head(2))     # Mostra as 2 primeiras linhas
print(df.info())      # Mostra os tipos de dados e colunas
print(df.describe())  # Mostra média, mínimo e máximo das colunas numéricas


O head() serve para dar uma olhada no começo da tabela, o info() mostra a estrutura das colunas e o describe() calcula automaticamente estatísticas básicas como média, menor valor e maior valor.
4. Filtrando Informações
Para buscar apenas os registros que interessam, basta colocar uma condição dentro dos colchetes, sem precisar criar um laço de repetição.
# Filtra produtos que custam mais de R$ 100
caros = df[df["preco"] > 100]

# Seleciona apenas duas colunas específicas
resumo = df[["produto", "preco"]]

Quando passamos df["preco"] > 100, o Pandas verifica toda a coluna de uma vez e devolve apenas as linhas que atendem à condição.

5. Criando Colunas e Ordenando
Também é simples fazer contas entre colunas inteiras e organizar a tabela em ordem crescente ou decrescente.
# Cria uma coluna nova multiplicando preço pelo estoque
df["valor_total"] = df["preco"] * df["estoque"]

# Ordena do maior valor total para o menor
df_ordenado = df.sort_values(by="valor_total", ascending=False)


A multiplicação df["preco"] * df["estoque"] calcula o resultado para todas as linhas ao mesmo tempo. Em seguida, o sort_values() reorganiza a tabela usando ascending=False para deixar os maiores valores no topo.
6. Limpando Dados Vazios ou Repetidos
Quando um arquivo vem com campos em branco ou linhas duplicadas, o Pandas corrige isso com poucos comandos.
# df_limpo = df.dropna()            Remove linhas com campos vazios
# df_preenchido = df.fillna(0)      Preenche campos vazios com 0
# df_unico = df.drop_duplicates()   Remove linhas repetidas

O dropna() apaga registros incompletos, o fillna() substitui valores ausentes por um valor padrão e o drop_duplicates() elimina repetições na tabela.

7. Resumo das Funções
Para que serve
# pd.read_csv() / df.to_csv() Lê e salva tabelas em arquivos 
# CSV.df.head() Mostra as primeiras linhas da tabela.
# df.info() Exibe o nome das colunas e os tipos de dados.
# df.describe() Calcula média, mínimo e máximo dos números.
# df.sort_values() Ordena a tabela por uma coluna.
# df.dropna() / df.fillna() Apaga ou preenche dados vazios.
# df.drop_duplicates() Remove linhas duplicadas.
8. Conclusão
O uso da biblioteca Pandas simplifica bastante o trabalho com dados em Python. Tarefas que antes exigiam várias linhas de código para ler arquivos, quebrar textos e fazer contas passam a ser resolvidas com comandos curtos e diretos, facilitando tanto a escrita quanto a leitura do programa.