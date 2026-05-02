import json
import pandas as pd
from pyecharts import options as opts

from pyecharts.charts import Pie
from streamlit_echarts import st_echarts


def render_basic_pie_chart():
    df = pd.read_csv('../../animation_movies_enriched_1878_2029.csv')
    genre_counts = df['Genre'].value_counts().head(10)
    data = [[k, v] for k, v in genre_counts.items()]
    c = (
        Pie()
        .add("", data)
        .set_global_opts(title_opts=opts.TitleOpts(title="Distribuição de Gêneros"))
        .set_series_opts(label_opts=opts.LabelOpts(formatter="{b}: {c}"))
    )
    st_echarts(options=json.loads(c.dump_options()))


ST_PIE_DEMOS = {
    "Pizza Básica": (
        render_basic_pie_chart,
        "https://gallery.pyecharts.org/#/Pie/pie_base",
    )
}
