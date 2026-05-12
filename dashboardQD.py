import pandas as pd
import numpy as np
from standardizer import columnsName, columnsType, mapColumn, convertPerncent
from consts import MAPPING_STADIUM, MAPPING_COACHES, COLUMNS_TODROP, NEW_COLUMNS_TOVALIDATE,MAPPING_VALIDATION_TYPES2
from QDIdentifier import completnessByYear,completnessByCol, completnessByColBoolean
import streamlit as st
import matplotlib.pyplot as plt
import altair as alt

ref = pd.read_csv('referencia.csv') 
#df = pd.read_csv('final.csv')
df1=pd.read_csv('dfCorrigidos/typo/typo_correct_0.05.csv')
df2=pd.read_csv('dfCorrigidos/typo/typo_correct_0.1.csv')
df3=pd.read_csv('dfCorrigidos/typo/typo_correct_0.2.csv')
df4=pd.read_csv('dfCorrigidos/typo/typo_correct_0.4.csv')


#df = pd.read_csv('dataGen/imputed_0.2.csv')


miss1 = completnessByColBoolean(df1)
miss2 = completnessByColBoolean(df2)
miss3 = completnessByColBoolean(df3)
miss4 = completnessByColBoolean(df4)


st.set_page_config(page_title="Dashboard de Qualidade de Dados", layout="wide")

# --- Título ---

# --- Sidebar: filtros ---
st.sidebar.header("Filtros")
colunas = st.sidebar.multiselect("Selecione as colunas:", df1.columns, default=sorted(df1.columns))
# --- Filtragem ---
#miss_filtrado = miss    
df_filtrado = df1

# --- Indicadores resumidos ---
# --- Dashboard compacto: Tipos de dados + Missing ---
with st.container():
    dfs = [miss1[colunas], miss2[colunas], miss3[colunas], miss4[colunas]]
    
    nomes = ["05%", "10%", "20%", "40%"]

    # Transformar em um DataFrame longo
    barras_list = []

    for df, nome in zip(dfs, nomes):
        # Contagem de valores faltantes por coluna
        barras = df.apply(lambda x: (x.isna() | (x == True)).sum())
        barras.name = "valor"
        barras = barras.reset_index().rename(columns={"index": "coluna"})
        barras["Porcentagens de ruído"] = nome
        # Filtrar apenas colunas com valores diferentes de zero
        barras = barras[barras["valor"] > 0]
        barras_list.append(barras)

    # Combinar todos em um DataFrame longo
    barras_long = pd.concat(barras_list, ignore_index=True)

    # Gráfico de barras agrupadas
    barras = alt.Chart(barras_long).mark_bar().encode(
        x=alt.X('coluna:N', title='Coluna', axis=alt.Axis(
            grid=True, 
            labelAngle=65,
            labelFontSize=14,
            titleFontSize=16
        )),
        y=alt.Y('valor:Q', title='Contagem de valores faltantes', 
                scale=alt.Scale(domain=[0, 600]),
                axis=alt.Axis(
                    labelFontSize=14,
                    titleFontSize=16
                )),
        color=alt.Color('Porcentagens de ruído:N', legend=alt.Legend(
            titleFontSize=16,
            labelFontSize=14
        )),
        xOffset='Porcentagens de ruído:N',  # Cria barras agrupadas
    )
    
    # Camada de texto com os valores
    texto = alt.Chart(barras_long).mark_text(
        align='center',
        baseline='bottom',
        dy=-5,  # Deslocamento vertical para posicionar acima da barra
        dx=-8,  # Deslocamento horizontal para a esquerda
        fontSize=16  # Tamanho da fonte maior
    ).encode(
        x=alt.X('coluna:N'),
        y=alt.Y('valor:Q'),
        text='valor:Q',
        xOffset='Porcentagens de ruído:N',
        color=alt.value('black')  # Cor do texto
    )
    
    # Combinar as camadas
    grafico = (barras + texto).properties(
        width=700,
        height=400
    )
    st.subheader('Dados Faltando por coluna')

    # Mostrar resultado
    registros_com_falta = df.isna().any(axis=1).sum()
    #st.write(f"Registros com ao menos 1 campo faltando: {registros_com_falta/len(df):.2%}")
    st.altair_chart(grafico, use_container_width=True)
# --- Dashboard compacto: Duplicados + Valores Únicos ---

with st.container():
    col1, col2, col3 = st.columns([1,1,2])

    # Duplicados
    with col1:
        colu1, colu2, colu3 = st.columns(3)
        with colu1:
            st.subheader("🔁 Duplicados")
        duplicated_mask = df1.duplicated(subset=['ID'], keep="first")
        df_duplicates = df1[duplicated_mask]
        with colu2:
            st.metric("Qtd. IDs duplicados", len(df_duplicates))
        with colu3:
            st.metric("% IDs duplicados", len(df_duplicates)/len(df1))
        st.dataframe(df_duplicates, height=300)
    # Valores únicos

with col2:
    st.subheader("✅ Acurácia comparado a Master")
    df_diff = pd.DataFrame(columns=df.columns)

    COLUNAS_VERIFICAR = ["arena", "tecnico_mandante", "tecnico_visitante", "visitante", "mandante"]

    # --- 2. Coletar todos os valores únicos de referência do DataFrame 'ref' ---
    valores_unicos_ref = pd.concat([ref[col].astype(str) for col in COLUNAS_VERIFICAR]).unique()
    set_ref = set(valores_unicos_ref)

    # --- 3. Filtrar o DataFrame 'df' para encontrar as inconsistências ---
    mascara_inconsistente = pd.Series(False, index=df1.index)

    for coluna in COLUNAS_VERIFICAR:
        df_col_str = df4[coluna].astype(str)
        mascara_nao_encontrado = ~df_col_str.isin(set_ref)
        mascara_inconsistente = mascara_inconsistente | mascara_nao_encontrado

    # --- 4. Resultado Final ---
    df_inconsistente = df4[mascara_inconsistente].copy()

    st.metric(label=f"Número total de linhas inconsistentes encontradas:", value=len(df_inconsistente)/len(df4))
    st.dataframe(df_inconsistente)

with col3:
        st.subheader("Valores únicos por coluna")

# Colunas alvo (5 grupos)
        cols_obj = ['mandante', 'visitante', 'arena', 'tecnico_mandante', 'tecnico_visitante']

        # --- Substitua df3, df4, df5 pelos seus DataFrames reais ---
        # Exemplo: df3 = df_noise_5; df4 = df_noise_10; df5 = df_noise_20
        # (Estou assumindo que df2 e ref já existem no ambiente)
        dfs = [df1, df2, df3, df4, ref]
        nomes = ["05%", "10%", "20%", "40%", "ref"]

        # monta linhas com contagem de únicos para cada coluna e cada df
        barras_list = []
        for df, nome in zip(dfs, nomes):
            # Para cada coluna conta os valores únicos (ignora NaN por padrão)
            rows = []
            for col in cols_obj:
                n_uniques = int(df[col].nunique()) if (col in df.columns) else 0
                rows.append({"coluna": col, "unicos": n_uniques, "grupo": nome})
            barras_list.append(pd.DataFrame(rows))

        barras_long = pd.concat(barras_list, ignore_index=True)

        # Gráfico de barras agrupadas (xOffset cria as barras lado-a-lado)
        barras = alt.Chart(barras_long).mark_bar(
            # contorno preto nas barras
            #stroke='black',
            strokeWidth=1,
        ).encode(
            x=alt.X('coluna:N',
                    title='Coluna',
                    axis=alt.Axis(
                        labelAngle=360,
                        labelFontSize=14,
                        titleFontSize=16,
                        labelColor='black',    # rótulos do eixo X em preto
                        titleColor='black',
                        ticks=True,    # título do eixo X em preto
                        tickColor='black',     # marcações (ticks) pretas
                        domainColor='black',   # linha do eixo X preta
                        domain=True
                    )),
            y=alt.Y('unicos:Q',
                    title='Qtd. Valores Únicos',
                    scale=alt.Scale(domain=[0, 210]),
                    axis=alt.Axis(
                        labelFontSize=14,
                        titleFontSize=16,
                        labelColor='black',    # rótulos do eixo Y em preto
                        titleColor='black',    # título do eixo Y em preto
                        tickColor='black',     # marcações (ticks) pretas
                        ticks=True,    # título do eixo X em preto
                        domainColor='black', 
                        domain=True,  # linha do eixo Y preta
                        grid=True,
                        gridColor='lightgray'
                    )),
            color=alt.Color('grupo:N',
                            title='Ruídos',
                            legend=alt.Legend(
                                titleFontSize=16,
                                labelFontSize=14,
                                titleColor='black',   # título da legenda preto
                                labelColor='black'    # labels da legenda pretos
                            )),
            xOffset='grupo:N',
            tooltip=[
                alt.Tooltip('grupo:N', title='Ruídos'),
                alt.Tooltip('coluna:N', title='Coluna'),
                alt.Tooltip('unicos:Q', title='Qtd. Únicos')
            ]
        )

        # Camada de texto com os valores (preto)
        texto = alt.Chart(barras_long).mark_text(
            align='center',
            baseline='bottom',
            dy=-5,
            dx=5,
            fontSize=12,
            color='black'   # garante texto preto
        ).encode(
            x=alt.X('coluna:N'),
            y=alt.Y('unicos:Q'),
            text=alt.Text('unicos:Q'),
            xOffset='grupo:N'
        )

        # Combinar as camadas
        grafico = (barras + texto).properties(
            width=700,
            height=420,
            background='white'  # fundo branco para melhor contraste
        )

        st.altair_chart(grafico, use_container_width=True)
# --- Acurácia comparado a Master ---
