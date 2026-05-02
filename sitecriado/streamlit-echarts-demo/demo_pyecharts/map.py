import json
import pandas as pd

from pyecharts import options as opts
from pyecharts.charts import Map
from streamlit_echarts import Map as st_Map
from streamlit_echarts import st_echarts


def render_map():
    df = pd.read_csv('../../animation_movies_enriched_1878_2029.csv')
    country_counts = df['Country_Origin'].value_counts().head(20)
    data = [[country, count] for country, count in country_counts.items()]
    try:
        with open("./data/countries.geo.json", "r") as f:
            map_obj = st_Map(
                "world",
                json.loads(f.read()),
            )
        c = Map(init_opts=opts.InitOpts(bg_color="white"))
        c.add("Filmes", data, "world")
        c.set_series_opts(label_opts=opts.LabelOpts(is_show=False))
        c.set_global_opts(
            title_opts=opts.TitleOpts(title="Países de Origem dos Filmes"),
            visualmap_opts=opts.VisualMapOpts(max_=country_counts.max()),
        )
        st_echarts(options=json.loads(c.dump_options()), map=map_obj, height="500px")
    except FileNotFoundError:
        st_echarts(options={"title": {"text": "Mapa não disponível - arquivo GeoJSON faltando"}})


ST_MAP_DEMOS = {
    "Mapa Mundial": (
        render_map,
        "https://gallery.pyecharts.org/#/Map/map_world",
    )
}
