# Dados

[English](data.md)

## Fontes

| Dado | Fonte |
|:--|:--|
| Custo mensal da cesta básica em São João del-Rei | [NEPE/UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php), com a metodologia do DIEESE |
| Índice de preços | IPCA, IBGE (número-índice, dez/1993 = 100) |

## Arquivos

- **`data/raw/basket_nominal.csv`**: custo em reais correntes (`cost_brl`), vazio nos meses sem coleta.
- **`data/raw/ipca_index.csv`**: número-índice do IPCA.
- **`data/raw/nepe_bulletins/`**: boletins anuais originais, de 1995 a 2010, em Word.
- **`data/processed/basket_items.csv`**: custo dos 13 itens, extraído dos boletins de 1995 a 2007 e 2009. Os de 2008 e 2010 são imagens e não foram lidos.
- **`data/processed/basket_real.csv`**: série usada nos modelos.

| Coluna de `basket_real.csv` | Significado |
|:--|:--|
| `date` | Mês, de jan/1995 a nov/2024 |
| `cost_brl` | Custo em reais correntes, com lacunas interpoladas |
| `interpolated` | 1 = mês sem coleta, preenchido por interpolação linear |
| `ipca_index` | Número-índice do IPCA |
| `cost_real` | Custo em reais de janeiro de 1995 |

## Itens da cesta

| Código em `basket_items.csv` | Português | Inglês | Quantidade mensal |
|:--|:--|:--|--:|
| `sugar` | Açúcar cristal | Crystal sugar | 3 kg |
| `rice` | Arroz | Rice | 3 kg |
| `coffee` | Café em pó | Ground coffee | 0,6 kg |
| `wheat_flour` | Farinha de trigo | Wheat flour | 1,5 kg |
| `beans` | Feijão preto | Black beans | 4,5 kg |
| `milk` | Leite tipo C | Milk | 7,5 L |
| `butter_margarine` | Manteiga ou margarina | Butter or margarine | 0,75 kg |
| `oil_lard` | Óleo de soja ou banha | Soybean oil or lard | 0,9 L |
| `bread` | Pão francês | Bread rolls | 120 un |
| `banana` | Banana | Bananas | 7,5 kg |
| `potato` | Batata | Potatoes | 6 kg |
| `tomato` | Tomate | Tomatoes | 9 kg |
| `beef` | Carne bovina de 2ª | Beef, second-grade cuts | 6 kg |

## Conferências

- **Soma dos itens:** em 146 de 147 meses, os 13 itens somam o valor da série. A exceção é out/2007, com diferença de R$ 0,06.
- **Erro no boletim:** em set/1998, o café aparece como "307". O valor correto, 3,07, faz a soma fechar, e a correção está registrada no código.
- **Meses sem coleta:** 32, concentrados em 1998, 2001, 2010 e 2019.
- **Salto em janeiro de 2018:** alta de 34% em um mês, sem explicação nos arquivos.
