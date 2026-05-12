import pandas as pd
from preprocesser import brasileirao, transfermarkt, brFootball
from QDIdentifier import completnessByCol, dataTypeByCol, fakeCompletnessString, rowIsValid, completnessByYear, printMiss, duplicatedById
from integrator import integrateNewColumns, integrateAndValidateInt, integrateAndValidateStr
from standardizer import columnsName, columnsType, removeFalseCompleteness,convertPerncent
from consts import MAPPING_VALIDATION_TYPES, COLUMNS_TOVALIDATE_ROW, COLUMNS_TODROP

# get data
#################################################

df = brasileirao(False)
df_mkt_add, df_mkt_val = transfermarkt()
df_br_add, df_br_val = brFootball()

df_dupli = pd.concat([df, df_br_val, df_mkt_val], ignore_index=True)
duplicatedById(df_dupli)
df = removeFalseCompleteness(df)
print('missing data complete!')

# add new columns in main df
#################################################
df = integrateNewColumns(df, df_mkt_add)
# git + colunas novas de transfermarkt
df.to_csv('dataOutput/brasileiraoMarkt.csv', index=False)

df = integrateNewColumns(df, df_br_add)
#git+transfer + brFootball
df.to_csv('dataOutput/brasileiraoBR.csv', index=False)
#print(df['ano'].value_counts())s

completnessByYear(df)

# integrate same columns in main df
#################################################

# equalize columns name
df_mkt_val = columnsName(df_mkt_val)
df_br_val = columnsName(df_br_val)
# identify data types
#print(dataTypeByCol(df_mkt_val))   
df = convertPerncent(df)

# equalize datatype
df_mkt_val = columnsType(df_mkt_val)
df_br_val = columnsType(df_br_val)
df = columnsType(df)
df, i_list = integrateAndValidateInt(df, df_mkt_val, df_br_val)
df = integrateAndValidateStr(df, df_mkt_val)
df = removeFalseCompleteness(df)
df = df.drop(columns=COLUMNS_TODROP)
df = columnsType(df)

anos=[2020,2021,2022,2023]
df = df.loc[df['ano'].isin(anos)]
#miss = completnessByCol(df)
#printMiss(miss)
df.to_csv('final.csv', index = False)
df.to_csv('referencia.csv', index = False)

completnessByYear(df)

#print(df['ano'].value_counts()) 