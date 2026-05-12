
# git vem estats integrada + aux integrada (PRONTA)
#           ^
#           ^----------------------------¬                        
# kaggle e markt vem colunas ainda nao existentes + dados para validação
#                                                       |-----padronizar no padrao de stats
#                                                       |
#                                                       +----------- verificação de dados para serem preenchidos (integrados) 
#                                                       |               ou substituidos como forma de aumentar a metrica acuracia
#                                                    stats+cols


import pandas as pd
from preprocesser import transfermarkt, brasileirao, brFootball
import numpy as np
from consts import MAPPING_VALIDATION_TYPES, COLUMNS_TOVALIDATE_ROW
from QDIdentifier import intIsValid, rowIsValid

def integrateNewColumns(df, df_add):
    cols = df_add.columns

    df = df.merge(
        df_add[list(cols)],
        left_on=["ref_id"],
        right_on=["ref_id"],
        how="left",
        #indicator=True
    )
    return df

def integrateAndValidateInt(df, df1, df2):
    index_change=[]
    cols = MAPPING_VALIDATION_TYPES['int']
    rm = ['mandante_Placar', 'visitante_Placar', 'ano', 'rodata']
    for i in rm:
        cols.remove(i)

    for i in df.index:
        row1 = df1.loc[df1["ref_id"] == (df.loc[i]["ref_id"])]
        row2 = df2.loc[df2["ref_id"] == (df.loc[i]["ref_id"])]

        #print(f'\n\n\nis valid: {rowIsValid(df.iloc[i])}')
        #print(f'{df.iloc[i][COLUMNS_TOVALIDATE_ROW]}')
        for col in cols:
            cell = df.loc[i, col]
            celldf1 = np.nan
            celldf2 = np.nan
            if(not row1.empty and col in row1.columns):
                celldf1 = row1[col].values[0]
            if(not row2.empty and col in row2.columns):
                celldf2 = row2[col].values[0]

            if(intIsValid(cell) and intIsValid(celldf1) and intIsValid(celldf2) and celldf1 == celldf2 and celldf1 != cell):  # essa validacao nao é necessaria
                #print(f'row is valid and wrong: {cell} - {celldf1} - {celldf2} \n')      
                cell = celldf1  

            if((not intIsValid(cell)) and (not row2.empty) and (col in row2.columns)):
                celldf2 = row2[col].values[0]
                if(intIsValid(celldf2)):
                    #print('\n'+f'row is invalid and df2: {cell} - {celldf2} \n')
                    cell = celldf2
                    index_change.append(i)

            elif((not intIsValid(cell)) and (not row1.empty) and (col in row1.columns)):
                celldf1 = row1[col].values[0]

                if(intIsValid(celldf1)):
                    #print('\n'+f'row is invalid df1: {cell} - {celldf1} \n')          
                    cell = celldf1
                    index_change.append(i)
    
            df.loc[i, col] = cell
                                                                                                
    return df, list(set(index_change))

def integrateAndValidateStr(df, df1):
    cols = MAPPING_VALIDATION_TYPES['obj']
    rm = ['mandante', 'visitante']
    for i in rm:
        cols.remove(i)
        
    for i in df.index:
        row1 = df1.loc[df1["ref_id"] == (df.loc[i]["ref_id"])]

        for col in cols:
            if  df.loc[i, col] in [np.nan] and df1.loc[i, col] not in [np.nan]:
                #print(f'master missing: {df.loc[i, col]} - {df1.loc[i, col]}')
                df.loc[i, col] =  df1.loc[i, col]
    return df