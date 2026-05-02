import streamlit as st
import pandas as pd
from streamlit_echarts import st_echarts

# Carregar os dados
df = pd.read_csv('streamlit-echarts-demo/animation_movies_enriched_1878_2029.csv')

st.title('Análise de Filmes de Animação')

st.write('Dados carregados:', df.shape)

# Demo de gráfico de pizza do repositório streamlit-echarts-demo
st.header("Demo: Gráfico de Pizza Simples")

def render_pie_simple():
    options = {
        "title": {
            "text": "Referer of a Website",
            "subtext": "Fake Data",
            "left": "center",
        },
        "tooltip": {"trigger": "item"},
        "legend": {"orient": "vertical", "left": "left"},
        "series": [
            {
                "name": "Access From",
                "type": "pie",
                "radius": "50%",
                "data": [
                    {"value": 1048, "name": "Search Engine"},
                    {"value": 735, "name": "Direct"},
                    {"value": 580, "name": "Email"},
                    {"value": 484, "name": "Union Ads"},
                    {"value": 300, "name": "Video Ads"},
                ],
                "emphasis": {
                    "itemStyle": {
                        "shadowBlur": 10,
                        "shadowOffsetX": 0,
                        "shadowColor": "rgba(0, 0, 0, 0.5)",
                    }
                },
            }
        ],
    }
    st_echarts(options=options)

render_pie_simple()

