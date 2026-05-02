import json
import pandas as pd
from pyecharts import options as opts

from pyecharts.charts import Graph
from streamlit_echarts import st_echarts


def render_basic_graph_chart():
    df = pd.read_csv('../../animation_movies_enriched_1878_2029.csv')
    style_counts = df['Animation_Style'].value_counts().head(10)
    nodes = [{"name": style, "symbolSize": count / 10} for style, count in style_counts.items()]
    links = []  # No links for simplicity
    c = (
        Graph()
        .add("", nodes, links, repulsion=8000)
        .set_global_opts(title_opts=opts.TitleOpts(title="Estilos de Animação"))
    )
    st_echarts(options=json.loads(c.dump_options()))


ST_GRAPH_DEMOS = {
    "Gráfico Básico": (
        render_basic_graph_chart,
        "https://gallery.pyecharts.org/#/Graph/graph_base",
    )
}
