import json
import pandas as pd
import streamlit as st
import pyecharts.options as opts
from pyecharts.charts import Bar
from streamlit_echarts import st_echarts


def render_movies_bar_chart():
    df = pd.read_csv('../../animation_movies_enriched_1878_2029.csv')
    decade_counts = df['Decade'].value_counts().sort_index()
    b = (
        Bar()
        .add_xaxis(decade_counts.index.tolist())
        .add_yaxis("Número de Filmes", decade_counts.values.tolist())
        .set_global_opts(
            title_opts=opts.TitleOpts(
                title="Filmes de Animação por Década", subtitle="Dados de animation_movies_enriched_1878_2029.csv"
            ),
            toolbox_opts=opts.ToolboxOpts(),
        )
    )
    st_echarts(
        options=json.loads(b.dump_options()), key="echarts"
    )


ST_BAR_DEMOS = {
    "Filmes por Década": (
        render_movies_bar_chart,
        "https://gallery.pyecharts.org/#/Bar/bar_base",
    )
}
