import streamlit as st
import pandas as pd
from pathlib import Path
from echarts_theme import st_echarts


DATA_FILE = Path(__file__).resolve().parents[1] / 'animation_movies_enriched_1878_2029.csv'

# Carregar os dados
df = pd.read_csv(DATA_FILE)

def render_mpaa_analysis():
    st.header('Análise de Classificação MPAA')
    st.markdown('Explore a distribuição de filmes por classificação MPAA e compare métricas financeiras médias por rating.')

    known_ratings = ['G', 'PG', 'PG-13', 'R', 'NC-17', 'Não classificado']

    df['MPAA_Rating'] = (
        df['MPAA_Rating']
        .fillna('Não classificado')
        .replace('', 'Não classificado')
    )

    df_filtered = df[df['MPAA_Rating'].isin(known_ratings)].copy()

    mpaa_counts = (
        df_filtered['MPAA_Rating']
        .value_counts()
        .rename_axis('rating')
        .reset_index(name='count')
        .sort_values('count', ascending=False)
    )

    mpaa_distribution = [
        {"value": int(row['count']), "name": row['rating']}
        for _, row in mpaa_counts.iterrows()
    ]

    chart_data = (
        df_filtered.groupby('MPAA_Rating', dropna=False)
        [['Budget_Million_USD', 'Box_Office_Million_USD']]
        .mean()
        .reset_index()
        .replace({pd.NA: 0})
    )
    chart_data['Budget_Million_USD'] = pd.to_numeric(chart_data['Budget_Million_USD'], errors='coerce').fillna(0)
    chart_data['Box_Office_Million_USD'] = pd.to_numeric(chart_data['Box_Office_Million_USD'], errors='coerce').fillna(0)

    ratings = chart_data['MPAA_Rating'].astype(str).tolist()
    avg_budget = chart_data['Budget_Million_USD'].round(2).tolist()
    avg_box_office = chart_data['Box_Office_Million_USD'].round(2).tolist()

    col1, col2 = st.columns(2)
    with col1:
        legend_selected = {item['name']: False for item in mpaa_distribution}
        pie_opts = {
            'title': {'text': 'Distribuição MPAA', 'left': 'center'},
            'tooltip': {'trigger': 'item', 'formatter': '{b}: {c} filmes ({d}%)'},
            'legend': {
                'orient': 'horizontal',
                'left': 'center',
                'bottom': '0%',
                'selected': legend_selected,
                'selectedMode': 'multiple',
            },
            'series': [
                {
                    'type': 'pie',
                    'radius': ['35%', '60%'],
                    'avoidLabelOverlap': True,
                    'label': {
                        'show': True,
                        'position': 'outside',
                        'formatter': '{b}: {d}%',
                    },
                    'labelLine': {'length': 15, 'length2': 10},
                    'data': mpaa_distribution,
                    'itemStyle': {
                        'borderColor': '#fff',
                        'borderWidth': 2,
                    },
                    'emphasis': {
                        'itemStyle': {
                            'shadowBlur': 15,
                            'shadowOffsetX': 0,
                            'shadowColor': 'rgba(0, 0, 0, 0.4)',
                        }
                    },
                }
            ],
        }
        st_echarts(options=pie_opts, height='420px', key='mpaa_pie')

        st.markdown(
            """
            **O que cada setor representa:**  
            - **G:** filmes adequados para todos os públicos.  
            - **PG:** orientação dos pais recomendada; algumas cenas podem não ser apropriadas para crianças.  
            - **PG-13:** alguns conteúdos podem ser inapropriados para menores de 13 anos.  
            - **R:** restrito; menores de 17 anos devem estar acompanhados de um adulto.  
            - **NC-17:** proibido para menores de 17 anos.  
            - **Não classificado:** filmes sem classificação MPAA disponível.
            """
        )

    with col2:
        bar_opts = {
            'title': {'text': 'Média de Orçamento e Bilheteria por MPAA', 'left': 'center'},
            'tooltip': {'trigger': 'axis', 'axisPointer': {'type': 'shadow'}},
            'legend': {'data': ['Orçamento Médio', 'Bilheteria Média'], 'bottom': 0},
            'xAxis': {'type': 'category', 'data': ratings, 'axisLabel': {'rotate': 30, 'interval': 0}},
            'yAxis': {'type': 'value', 'name': 'Milhões USD'},
            'series': [
                {'name': 'Orçamento Médio', 'type': 'bar', 'data': avg_budget, 'itemStyle': {'color': '#5470c6'}},
                {'name': 'Bilheteria Média', 'type': 'bar', 'data': avg_box_office, 'itemStyle': {'color': '#91cc75'}},
            ],
            'grid': {'left': '10%', 'right': '10%', 'bottom': '15%'},
        }
        st_echarts(options=bar_opts, height='380px', key='mpaa_bar')

    st.markdown('### Tabela resumida por classificação MPAA')
    # st.dataframe(
    #     chart_data.rename(columns={
    #         'MPAA_Rating': 'MPAA',
    #         'Budget_Million_USD': 'Orçamento Médio (M USD)',
    #         'Box_Office_Million_USD': 'Bilheteria Média (M USD)'
    #     }),
    #     use_container_width=True,
    #     height=300,
    # )


render_mpaa_analysis()

