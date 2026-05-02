import json
import pandas as pd
import pyecharts.options as opts

from pyecharts.charts import Line
from streamlit_echarts import st_echarts


def render_basic_line_chart():
    df = pd.read_csv('../../animation_movies_enriched_1878_2029.csv')
    year_counts = df['Release_Year'].value_counts().sort_index().tail(50)
    c = (
        Line()
        .add_xaxis(year_counts.index.astype(str).tolist())
        .add_yaxis("Número de Filmes", year_counts.values.tolist())
        .set_global_opts(title_opts=opts.TitleOpts(title="Lançamentos de Filmes por Ano"))
    )
    st_echarts(options=json.loads(c.dump_options()))


ST_LINE_DEMOS = {
    "Linha Básica": (
        render_basic_line_chart,
        "https://gallery.pyecharts.org/#/Line/line_base",
    )
}
