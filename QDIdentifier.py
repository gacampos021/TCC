import numpy as np
import pandas as pd
from consts import COLUMNS_TOVALIDATE_ROW

def completnessByCol(df, cols=[]): 
    if len(cols) == 0:
       cols = df.columns
    col=pd.DataFrame(index=['missing'],columns=cols)
    for i in col:
        mis = df[i].isna().sum()
        col.loc[i, 'missing']=mis
    return col['missing']
    #return col

def completnessByColBoolean(df, cols=[]): 
    if len(cols) == 0:
       cols = df.columns
    col=pd.DataFrame(columns=cols)
    for i in col:
        if i in ['ano']:
            col[i] = df[i]
        else:
            col[i] = df[i].isna()
    return col


def duplicated(df): 
    return df.duplicated().sum()

def uniqueByCol(df):
    return np.sort(df.unique())

def dataTypeByCol(df):
    return pd.DataFrame(df.dtypes, columns=['Tipo de Dado'])

def fakeCompletnessString(df):
    return (df == "nan").sum()

def intIsValid(cell):
    # verifica se NÃO é nulo
    if pd.isna(cell):
        return False
    
    # tenta converter para inteiro
    try:
        int(cell)
        if(cell >= 0):
            return True
    except (ValueError, TypeError):
        return False

def rowIsValid(row):
    return not ((row[COLUMNS_TOVALIDATE_ROW] == 0).all() or (row[COLUMNS_TOVALIDATE_ROW] == np.nan).all())

def completnessByYear(df):
    with open('report_missby_year.txt', 'w') as f:
        f.write('\n\n------------------------------------------------------------------------------\n')
        years = df['ano'].unique()
        for i in years:
            df_ano = df.loc[df['ano'] == i]
            miss = completnessByCol(df_ano)
            f.write('\n\n\t'+str(i) + '\n')
            for j in miss.columns:
                f.write('\t'+str(j)+' - '+str(miss.iloc[0][j]) + '\n')

def printMiss(df):
    for i in df.columns:
        print(df[i])
       
def duplicatedById(df):
    qnt_total = len(df.index)
    qnt_unique = len(df['ref_id'].unique())
    print(f'porcentagem de ids duplicados: {qnt_unique/qnt_total}')

