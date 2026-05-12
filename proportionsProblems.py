import pandas as pd
from consts import MAPPING_VALIDATION_TYPES2
from standardizer import columnsName
from QDIdentifier import completnessByCol
import matplotlib.pyplot as plt
from standardizer import removeFalseCompleteness
import random


def findProportionString():
    cols = MAPPING_VALIDATION_TYPES2['obj']
    cols_use = []
    df = pd.read_csv('dataOutput/brasileirao.csv')


    for i in cols:
        if i in df.columns:
            cols_use.append(i)

    df = df[cols_use]
    for col in cols_use:
        print(df[col].value_counts())
        # printar no arquivo (coluna.txt)

def findProportionsMissing():
    print('finding proportions')
    df = pd.read_csv('dataOutput/brasileirao.csv')
    df_br = pd.read_csv('data/BR-Football-Dataset.csv')
    df_br = columnsName(df_br)
    df_mkt = pd.read_csv('data/mundo_transfermarkt.csv')
    df_mkt = columnsName(df_mkt)
    removeFalseCompleteness(df)
    df = df.select_dtypes(exclude=['object'])
    df_br = df_br.select_dtypes(exclude=['object'])
    df_mkt = df_mkt.select_dtypes(exclude=['object'])

    miss = completnessByCol(df)
    total = miss.sum()
    hist_data = miss/total
 
    miss_br = completnessByCol(df_br)
    total_br = miss_br.sum()
    hist_data_br = miss_br/total_br

        
    
    miss_mkt = completnessByCol(df_mkt)
    total_mkt = miss_mkt.sum()
    hist_data_mkt = miss_mkt/total_mkt

    dict_return = {}

    for i in df.columns:
        if i == "ID":
            continue
        count = 1
        mean = float(hist_data[i])
        if i in df_br.columns:
            mean += hist_data_br[i]
            count += 1
        
        if i in df_mkt.columns:
            mean += hist_data_mkt[i]
            count += 1

        mean = mean/count
        if mean < 0.01:
            mean = 0.04
        dict_return[i] = float(mean)
    print('proportions found!')

    #return dict_return

     # Plotar histograma
    plt.figure(figsize=(8,6))
    pd.Series(dict_return).plot(kind="barh", color="skyblue", edgecolor="black")
    
    # Customização
    plt.xlim(0, 0.26)  # limite no eixo X
    plt.xlabel("Proporção de missing")
    plt.ylabel("Colunas")
    plt.title("Proporção de valores faltantes por coluna")
    plt.grid(axis="x", linestyle="--", alpha=0.7)

    plt.tight_layout()
    plt.show()

#findProportionString()
#removeFalseCompleteness(df_mkt)
#findProportionsMissing()



# A maação. Problemas para replicarmos sao: 
    #inconsistencia de tipos(ior parte dos problemas relatados foi no contexto de integrnao da pra usar -> quebra) 
    #duplicidade    #a principio nao tem metodo apenas evitar duplicar registros com outros problemas de qd
    

    #padroes
    #verificar proporção de utilização de cada padrao 
    #duvida -> nome dos times interfere no dashboard, mais opcoes para selecionar no dashboard

    #df_standard = pd.read_csv('dataOutput/brasileirao.csv')
    #df_


    #completude.
    #proporcao de dados faltando na base do git original pos integração com stats
    
    #df_miss = pd.read_csv('dataOutput/brasileirao.csv')

    #fake complletude
    #caso de zeros que nao passam pelo filtro de missing, mas o dado nao corresponde a um valor de fato
    #duvida -> talvez nao seja necessario de fato uma falsa completude, a completude padrão ja pode ser preenchida com zeros para nao quebrar os dashboards

