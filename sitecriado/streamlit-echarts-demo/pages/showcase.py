import os
import streamlit as st
import polars as pl
from streamlit_echarts import JsCode
from echarts_theme import st_echarts

# --- CONSTANTS ---
PRIORITIES = ["Critical", "High", "Medium", "Low"]

# Translation dictionaries
GENRE_TRANSLATION = {
    "Action": "Ação",
    "Adventure": "Aventura",
    "Animation": "Animação",
    "Comedy": "Comédia",
    "Crime": "Crime",
    "Documentary": "Documentário",
    "Drama": "Drama",
    "Family": "Família",
    "Fantasy": "Fantasia",
    "History": "História",
    "Horror": "Horror",
    "Music": "Música",
    "Musical": "Musical",
    "Mystery": "Mistério",
    "Romance": "Romance",
    "Science Fiction": "Ficção Científica",
    "TV Movie": "Filme para TV",
    "Thriller": "Suspense",
    "War": "Guerra",
    "Western": "Faroeste",
}

COUNTRY_TRANSLATION = {
    "Afghanistan": "Afeganistão",
    "Albania": "Albânia",
    "Argentina": "Argentina",
    "Armenia": "Armênia",
    "Australia": "Austrália",
    "Austria": "Áustria",
    "Azerbaijan": "Azerbaijão",
    "Bahrain": "Bahrein",
    "Bangladesh": "Bangladesh",
    "Belarus": "Belarus",
    "Belgium": "Bélgica",
    "Belize": "Belize",
    "Bolivia": "Bolívia",
    "Bosnia and Herzegovina": "Bósnia e Herzegovina",
    "Brazil": "Brasil",
    "Bulgaria": "Bulgária",
    "Burkina Faso": "Burkina Faso",
    "Cambodia": "Cambodja",
    "Cameroon": "Camarões",
    "Canada": "Canadá",
    "Chile": "Chile",
    "China": "China",
    "Colombia": "Colômbia",
    "Congo": "Congo",
    "Costa Rica": "Costa Rica",
    "Cote D'Ivoire": "Costa do Marfim",
    "Croatia": "Croácia",
    "Cuba": "Cuba",
    "Cyprus": "Chipre",
    "Czech Republic": "República Tcheca",
    "Czechoslovakia": "Tchecoslováquia",
    "Denmark": "Dinamarca",
    "Dominican Republic": "República Dominicana",
    "East Germany": "Alemanha Oriental",
    "Ecuador": "Equador",
    "Egypt": "Egito",
    "Estonia": "Estônia",
    "Ethiopia": "Etiópia",
    "Faeroe Islands": "Ilhas Faroé",
    "Falkland Islands": "Ilhas Malvinas",
    "Fiji": "Fiji",
    "Finland": "Finlândia",
    "France": "França",
    "Georgia": "Geórgia",
    "Germany": "Alemanha",
    "Greece": "Grécia",
    "Guatemala": "Guatemala",
    "Hong Kong": "Hong Kong",
    "Hungary": "Hungria",
    "Iceland": "Islândia",
    "India": "Índia",
    "Indonesia": "Indonésia",
    "Iran": "Irã",
    "Ireland": "Irlanda",
    "Israel": "Israel",
    "Italy": "Itália",
    "Jamaica": "Jamaica",
    "Japan": "Japão",
    "Jordan": "Jordânia",
    "Kazakhstan": "Cazaquistão",
    "Kenya": "Quênia",
    "Kuwait": "Kuwait",
    "Latvia": "Letônia",
    "Lebanon": "Líbano",
    "Lithuania": "Lituânia",
    "Luxembourg": "Luxemburgo",
    "Macedonia": "Macedônia",
    "Madagascar": "Madagascar",
    "Malaysia": "Malásia",
    "Martinique": "Martinica",
    "Mauritius": "Maurício",
    "Mexico": "México",
    "Moldova": "Moldávia",
    "Montenegro": "Montenegro",
    "Netherlands": "Países Baixos",
    "New Zealand": "Nova Zelândia",
    "Nicaragua": "Nicarágua",
    "Niger": "Níger",
    "Nigeria": "Nigéria",
    "North Korea": "Coreia do Norte",
    "Northern Ireland": "Irlanda do Norte",
    "Norway": "Noruega",
    "Pakistan": "Paquistão",
    "Palestinian Territory": "Territórios Palestinos",
    "Panama": "Panamá",
    "Paraguay": "Paraguai",
    "Peru": "Peru",
    "Philippines": "Filipinas",
    "Poland": "Polônia",
    "Portugal": "Portugal",
    "Puerto Rico": "Porto Rico",
    "Qatar": "Qatar",
    "Romania": "Romênia",
    "Russia": "Rússia",
    "San Marino": "San Marino",
    "Saudi Arabia": "Arábia Saudita",
    "Serbia": "Sérvia",
    "Serbia and Montenegro": "Sérvia e Montenegro",
    "Singapore": "Singapura",
    "Slovakia": "Eslováquia",
    "Slovenia": "Eslovênia",
    "South Africa": "África do Sul",
    "South Korea": "Coreia do Sul",
    "Soviet Union": "União Soviética",
    "Spain": "Espanha",
    "Sri Lanka": "Sri Lanka",
    "Swaziland": "Suazilândia",
    "Sweden": "Suécia",
    "Switzerland": "Suíça",
    "Syrian Arab Republic": "Síria",
    "Taiwan": "Taiwan",
    "Thailand": "Tailândia",
    "Tunisia": "Tunísia",
    "Turkey": "Turquia",
    "Uganda": "Uganda",
    "Ukraine": "Ucrânia",
    "United Arab Emirates": "Emirados Árabes Unidos",
    "United Kingdom": "Reino Unido",
    "United States": "Estados Unidos",
    "United States of America": "Estados Unidos",
    "Uruguay": "Uruguai",
    "Uzbekistan": "Uzbequistão",
    "Venezuela": "Venezuela",
    "Vietnam": "Vietnã",
    "Yugoslavia": "Iugoslávia",
    "Zambia": "Zâmbia",
    "Zimbabwe": "Zimbábue",
}

DECADE_TRANSLATION = {
    "1870s": "1870",
    "1880s": "1880",
    "1890s": "1890",
    "1900s": "1900",
    "1910s": "1910",
    "1920s": "1920",
    "1930s": "1930",
    "1940s": "1940",
    "1950s": "1950",
    "1960s": "1960",
    "1970s": "1970",
    "1980s": "1980",
    "1990s": "1990",
    "2000s": "2000",
    "2010s": "2010",
    "2020s": "2020",
}


# --- DATA LOADING ---
@st.cache_data
def get_dataset():
    csv_path = os.path.join(os.path.dirname(__file__), "..", "animation_movies_enriched_1878_2029.csv")
    df = pl.read_csv(csv_path)
    df = df.with_columns(
        pl.col("Release_Year").cast(pl.Int32),
        pl.col("TMDB_Rating").cast(pl.Float32),
        pl.col("Box_Office_Million_USD").cast(pl.Float32),
    )
    return df


df = get_dataset()
max_year = df["Release_Year"].max()

# Process genres to get unique single genres
# Extract genres by splitting the comma-separated values
def extract_genres_from_df(dataframe):
    genres_set = set()
    for genre_str in dataframe['Genre'].drop_nulls().to_list():
        if genre_str:
            # Handle both comma-separated and pipe-separated formats
            genre_str = genre_str.replace("|", ", ")
            genres = [g.strip() for g in genre_str.split(", ")]
            genres_set.update([g for g in genres if g])
    # Translate genres to Portuguese
    translated_genres = [GENRE_TRANSLATION.get(g, g) for g in sorted(list(genres_set))]
    return sorted(translated_genres)

# Extract countries by splitting the comma-separated values
def extract_countries_from_df(dataframe):
    countries_set = set()
    for country_str in dataframe['Country_Origin'].drop_nulls().to_list():
        if country_str and country_str.strip():
            # Handle both comma-separated and pipe-separated formats
            country_str = country_str.replace("|", ", ")
            countries = [c.strip() for c in country_str.split(", ")]
            countries_set.update([c for c in countries if c])
    # Translate countries to Portuguese
    translated_countries = [COUNTRY_TRANSLATION.get(c, c) for c in sorted(list(countries_set))]
    return sorted(translated_countries)

# Reverse translation dictionaries for filtering
REVERSE_GENRE_TRANSLATION = {v: k for k, v in GENRE_TRANSLATION.items()}
REVERSE_COUNTRY_TRANSLATION = {v: k for k, v in COUNTRY_TRANSLATION.items()}
REVERSE_DECADE_TRANSLATION = {v: k for k, v in DECADE_TRANSLATION.items()}

# Extract decades by splitting the comma-separated values
def extract_decades_from_df(dataframe):
    excluded_decades = {"Unknown", "Unknown Era", "Unknown_Era", "unknown", "unknown era"}
    decades_set = set()
    for decade in dataframe['Decade'].drop_nulls().unique().to_list():
        if decade and str(decade).strip() not in excluded_decades:
            decades_set.add(decade)
    # Translate decades
    translated_decades = [DECADE_TRANSLATION.get(d, d) for d in sorted(list(decades_set))]
    return sorted(translated_decades)

unique_genres = extract_genres_from_df(df)
unique_countries = extract_countries_from_df(df)
unique_decades = extract_decades_from_df(df)

st.title(":material/bar_chart: Galeria de Filmes de Animação")
st.markdown(
    "Este dashboard é uma vitrine do **streamlit-echarts**, demonstrando como integrar "
    "visualizações altamente interativas do ECharts em apps Streamlit usando dados de filmes de animação.  \n"
    f"**Período de análise:** {df['Release_Year'].min()} a {max_year}"
)

# --- SIDEBAR: Filters + Info ---
with st.sidebar:
    st.title(":material/filter_alt: Filtros")
    selected_period = st.selectbox(
        "Período de Relatório",
        ["10 Anos", "20 Anos", "50 Anos", "100 Anos", "Todo o Período"],
        index=2,
        key="period",
        bind="query-params",
    )
    selected_genres = st.multiselect(
        "Gênero",
        options=unique_genres,
        default=[],
        key="genre",
        bind="query-params",
    )
    selected_countries = st.multiselect(
        "País de Origem",
        options=unique_countries,
        default=[],
        key="country",
        bind="query-params",
    )
    selected_decades = st.multiselect(
        "Década",
        options=unique_decades,
        default=[],
        key="decade",
        bind="query-params",
    )

# --- FILTER LOGIC ---

# 1. Period Filtering
period_offsets = {
    "10 Anos": 10,
    "20 Anos": 20,
    "50 Anos": 50,
    "100 Anos": 100,
}
if selected_period in period_offsets:
    current_start = max_year - period_offsets[selected_period]
    prev_start = current_start - period_offsets[selected_period]
else:  # All Time
    current_start = df["Release_Year"].min()
    prev_start = None


# 2. Categorical Filtering
def apply_categorical_filters(_base_df, genres, countries, decades):
    filtered = _base_df
    if genres:
        # Convert genre names back to English for filtering
        genres_en = [REVERSE_GENRE_TRANSLATION.get(g, g) for g in genres]
        # Filter for films that contain ANY of the selected genres
        def has_selected_genre(genre_str):
            if not genre_str:
                return False
            genre_str = genre_str.replace("|", ", ")
            film_genres = [g.strip() for g in genre_str.split(", ")]
            return any(g in genres_en for g in film_genres)
        
        filtered = filtered.filter(pl.col("Genre").map_elements(has_selected_genre, return_dtype=pl.Boolean))
    if countries:
        # Convert country names back to English for filtering
        countries_en = [REVERSE_COUNTRY_TRANSLATION.get(c, c) for c in countries]
        # Filter for films that contain ANY of the selected countries
        def has_selected_country(country_str):
            if not country_str or not country_str.strip():
                return False
            country_str = country_str.replace("|", ", ")
            film_countries = [c.strip() for c in country_str.split(", ")]
            return any(c in countries_en for c in film_countries)
        
        filtered = filtered.filter(pl.col("Country_Origin").map_elements(has_selected_country, return_dtype=pl.Boolean))
    if decades:
        # Convert decade names back to English for filtering
        decades_en = [REVERSE_DECADE_TRANSLATION.get(d, d) for d in decades]
        filtered = filtered.filter(pl.col("Decade").is_in(decades_en))
    return filtered


current_df = apply_categorical_filters(
    df.filter(pl.col("Release_Year") >= current_start),
    selected_genres,
    selected_countries,
    selected_decades,
)

# The following charts use current_df, which is built only from the sidebar filters above.
# No additional page-level filters are applied to these row 3 visuals.

# Previous period
if prev_start:
    prev_df = apply_categorical_filters(
        df.filter(
            (pl.col("Release_Year") >= prev_start)
            & (pl.col("Release_Year") < current_start)
        ),
        selected_genres,
        selected_countries,
        selected_decades,
    )
else:
    prev_df = None


# ==========================================
# ROW 1: KPIs (4 metrics)
# ==========================================
def get_kpis(data):
    if data is None or data.is_empty():
        return pl.DataFrame(
            {
                "total_movies": [0],
                "avg_rating": [0.0],
                "total_box_office": [0.0],
                "avg_box_office": [0.0],
            }
        )
    total_movies = data.height
    avg_rating = data["TMDB_Rating"].mean()
    total_box_office = data["Box_Office_Million_USD"].sum()
    avg_box_office = data["Box_Office_Million_USD"].mean()
    return pl.DataFrame(
        {
            "total_movies": [total_movies],
            "avg_rating": [avg_rating],
            "total_box_office": [total_box_office],
            "avg_box_office": [avg_box_office],
        }
    )


current_kpis = get_kpis(current_df)
prev_kpis = get_kpis(prev_df)


def get_delta(curr, prev, is_pct=False):
    if prev is None or prev == 0:
        return None
    if is_pct:
        return f"{curr - prev:+.1f}%"
    return f"{(curr - prev) / prev * 100:+.1f}%"


# Sparkline data: yearly aggregates over the current period
sparkline_df = (
    current_df.group_by("Release_Year")
    .agg(
        pl.len().alias("movies"),
        pl.col("TMDB_Rating").mean().alias("avg_rating"),
        pl.col("Box_Office_Million_USD").sum().alias("total_box_office"),
    )
    .sort("Release_Year")
    .fill_null(0)
)
if sparkline_df.is_empty():
    spark_movies = spark_rating = spark_box_office = None
else:
    spark_movies = sparkline_df["movies"].to_list()
    spark_rating = sparkline_df["avg_rating"].to_list()
    spark_box_office = sparkline_df["total_box_office"].to_list()

col1, col2, col3, col4 = st.columns(4)

with col1:
    val = current_kpis["total_movies"][0] or 0
    delta = (
        get_delta(val, prev_kpis["total_movies"][0]) if prev_kpis is not None else None
    )
    st.metric(
        "Total de Filmes",
        f"{val:,}",
        delta=delta,
        border=True,
        chart_data=spark_movies,
        chart_type="bar",
    )

with col2:
    val = current_kpis["avg_rating"][0] or 0
    delta = (
        get_delta(val, prev_kpis["avg_rating"][0])
        if prev_kpis is not None
        else None
    )
    st.metric(
        "Rating Médio",
        f"{val:.1f}",
        delta=delta,
        border=True,
        chart_data=spark_rating,
        chart_type="line",
    )

with col3:
    val = current_kpis["total_box_office"][0] or 0
    delta = (
        get_delta(val, prev_kpis["total_box_office"][0]) if prev_kpis is not None else None
    )
    st.metric(
        "Bilheteria Total (M USD)",
        f"{val:,.0f}",
        delta=delta,
        border=True,
        chart_data=spark_box_office,
        chart_type="area",
    )

with col4:
    val = current_kpis["avg_box_office"][0] or 0
    delta = (
        get_delta(val, prev_kpis["avg_box_office"][0])
        if prev_kpis is not None
        else None
    )
    st.metric(
        "Bilheteria Média (M USD)",
        f"{val:,.0f}",
        delta=delta,
        border=True,
        chart_data=None,  # No sparkline for this
        chart_type="line",
    )

# ==========================================
# ROW 2: "Como estamos evoluindo?"
# ==========================================
st.subheader(":material/trending_up: Como estamos evoluindo?")
st.caption(
    "Acompanhe o número de filmes e rating médio ao longo do tempo, e identifique mudanças de momentum ano a ano."
)
row2_1, row2_2 = st.columns([3, 2], gap="small")

with row2_1:
    # Aggregation by year
    trend_df = (
        current_df.group_by("Release_Year")
        .agg(
            pl.len().alias("movies"),
            pl.col("TMDB_Rating").mean().alias("avg_rating"),
        )
        .sort("Release_Year")
        .fill_null(0)
    )

    if trend_df.is_empty():
        st.info("Nenhum dado para os filtros selecionados.")
    else:
        years = trend_df["Release_Year"].to_list()

        trend_opts = {
            "title": {"text": "Tendência de Filmes e Rating", "left": "center", "top": 5},
            "toolbox": {
                "feature": {
                    "saveAsImage": {},
                    "dataView": {"readOnly": True},
                    "restore": {},
                    "magicType": {"type": ["line", "bar"]},
                }
            },
            "tooltip": {
                "trigger": "axis",
                "valueFormatter": JsCode(
                    "function(v){return Math.round(v * 10) / 10}"
                ),
            },
            "legend": {"bottom": "0"},
            "xAxis": {"type": "category", "data": years},
            "yAxis": [
                {"type": "value", "name": "Filmes"},
                {"type": "value", "name": "Rating", "position": "right"}
            ],
            "dataZoom": [
                {"type": "inside", "start": 0, "end": 100},
                {"type": "slider", "start": 0, "end": 100, "height": 20, "bottom": 30},
            ],
            "grid": {"bottom": "18%"},
            "series": [
                {
                    "name": "Filmes",
                    "type": "bar",
                    "data": trend_df["movies"].to_list(),
                },
                {
                    "name": "Rating Médio",
                    "type": "line",
                    "yAxisIndex": 1,
                    "smooth": True,
                    "data": trend_df["avg_rating"].to_list(),
                },
            ],
        }
        st_echarts(options=trend_opts, height="400px", key="trend", theme="streamlit")

with row2_2:
    # Year over Year Movies Growth
    yoy_df = (
        current_df.group_by("Release_Year")
        .agg(pl.len().alias("movies"))
        .sort("Release_Year")
    )

    if yoy_df.height <= 2:
        st.info("Precisa de pelo menos 3 anos de dados para mostrar crescimento.")
    else:
        yoy_df = yoy_df.with_columns(
            (
                (pl.col("movies") - pl.col("movies").shift(1))
                / pl.col("movies").shift(1)
                * 100
            ).alias("growth_pct")
        ).drop_nulls("growth_pct")

        years = yoy_df["Release_Year"].to_list()
        growth_vals = yoy_df["growth_pct"].round(1).to_list()

        # Conditional coloring: green for positive, red for negative
        bar_data = []
        for v in growth_vals:
            color = "#91cc75" if v >= 0 else "#ee6666"
            bar_data.append({"value": v, "itemStyle": {"color": color}})

        yoy_opts = {
            "title": {"text": "Crescimento Ano a Ano de Filmes", "left": "center", "top": 5},
            "toolbox": {
                "feature": {
                    "saveAsImage": {},
                    "dataView": {"readOnly": True},
                    "restore": {},
                }
            },
            "tooltip": {"trigger": "axis", "formatter": "{b}<br/>Crescimento: {c}%"},
            "xAxis": {"type": "category", "data": years},
            "yAxis": {"type": "value", "axisLabel": {"formatter": "{value}%"}},
            "grid": {"bottom": "20%", "containLabel": True},
            "series": [{"type": "bar", "data": bar_data, "label": {"show": False}}],
        }
        st_echarts(
            options=yoy_opts, height="400px", key="yoy_growth", theme="streamlit"
        )

# ==========================================
# ROW 3: "Where & What?"
# ==========================================
st.subheader(":material/explore: Onde e o quê?")
st.caption(
    "Analise o desempenho por categoria, mercado e produto para identificar onde se concentram as receitas e as margens."
)
st.caption(
    "Estes gráficos usam apenas os filtros aplicados na barra lateral 'Filtros'."
)
row3_1, row3_2, row3_3 = st.columns(3)

with row3_1:
    # Treemap: País → Gênero (tamanho=Bilheteria, cor=Rating)
    exploded_genres = (
        current_df
        .with_columns(
            pl.col("Genre")
            .fill_null("")
            .str.replace_all(r"\|", ", ")
            .str.split(", ")
            .alias("Genre_list")
        )
        .explode("Genre_list")
        .with_columns(pl.col("Genre_list").alias("Genre"))
        .filter((pl.col("Genre") != "") & (pl.col("Genre") != "Animation"))
    )
    tree_df = (
        exploded_genres.group_by("Country_Origin", "Genre")
        .agg(
            pl.col("Box_Office_Million_USD").sum().alias("revenue"),
            pl.col("TMDB_Rating").mean().alias("margin"),
        )
        .drop_nulls()
        .with_columns(
            pl.col("Genre").map_elements(lambda x: GENRE_TRANSLATION.get(x, x), return_dtype=pl.Utf8).alias("Genre_pt")
        )
    )

    if tree_df.is_empty():
        st.info("Sem dados para o treemap.")
    else:
        # Build hierarchical data
        tree_data = []
        for cat in sorted(tree_df["Country_Origin"].unique().to_list()):
            cat_pt = COUNTRY_TRANSLATION.get(cat, cat)
            children = []
            cat_rows = tree_df.filter(pl.col("Country_Origin") == cat)
            for row in cat_rows.to_dicts():
                children.append(
                    {
                        "name": row["Genre_pt"],
                        "value": [round(row["revenue"], 2), round(row["margin"], 1)],
                    }
                )
            tree_data.append({"name": cat_pt, "children": children})

        margin_min = tree_df["margin"].min()
        margin_max = tree_df["margin"].max()

        treemap_opts = {
            "backgroundColor": "#ffffff",
            "title": {"text": "País → Gênero", "left": "center"},
            "tooltip": {
                "formatter": JsCode(
                    "function(p){"
                    "var v=p.value;"
                    "if(!v||v.length<2)return p.name;"
                    "return p.name+'<br/>Bilheteria: $'+v[0].toLocaleString()+'M<br/>Rating: '+v[1].toFixed(1);"
                    "}"
                )
            },
            "visualMap": {
                "type": "continuous",
                "min": round(margin_min, 1) if margin_min is not None else -10,
                "max": round(margin_max, 1) if margin_max is not None else 30,
                "inRange": {"color": ["#aed9ff", "#4e6ef2", "#7c3aed"]},
                "dimension": 1,
                "calculable": True,
                "orient": "horizontal",
                "left": "center",
                "bottom": "0%",
                "text": ["Alto Rating", "Baixo Rating"],
            },
            "series": [
                {
                    "type": "treemap",
                    "data": tree_data,
                    "visibleMin": 300,
                    "roam": False,
                    "visualDimension": 1,
                    "itemStyle": {"borderWidth": 0, "color": "#ffffff"},
                    "label": {
                        "show": True,
                        "color": "#ffffff",
                        "fontSize": 12,
                        "overflow": "truncate",
                        "ellipsis": "...",
                    },
                    "levels": [
                        {
                            "itemStyle": {
                                "borderWidth": 0,
                                "gapWidth": 3,
                                "color": "#ffffff",
                            },
                            "upperLabel": {"show": True, "height": 20, "color": "#000"},
                            "label": {"color": "#000"},
                        },
                        {
                            "itemStyle": {
                                "borderWidth": 0,
                                "gapWidth": 1,
                            },
                            "label": {
                                "show": True,
                                "color": "#ffffff",
                                "overflow": "truncate",
                                "ellipsis": "...",
                            },
                            "emphasis": {
                                "label": {"color": "#ffffff"},
                                "itemStyle": {"borderColor": "#333"},
                            },
                        },
                    ],
                }
            ],
        }
        st_echarts(
            options=treemap_opts, height="450px", key="treemap", theme="streamlit"
        )

with row3_2:
    # Radar: Perfis por País (normalizado)
    radar_df = (
        current_df.filter(
            (pl.col("Country_Origin").is_not_null())
            & (pl.col("Country_Origin") != "")
        )
        .with_columns(
            pl.col("Country_Origin")
            .str.replace_all(r"\|", ", ")
            .str.split(", ")
            .alias("Country_list")
        )
        .explode("Country_list")
        .with_columns(pl.col("Country_list").alias("Country_Origin"))
        .filter((pl.col("Country_Origin") != "") & pl.col("Country_Origin").is_not_null())
        .group_by("Country_Origin")
        .agg(
            pl.col("Box_Office_Million_USD").sum().alias("revenue"),
            pl.col("TMDB_Rating").mean().alias("rating"),
            pl.len().alias("movies"),
        )
        .drop_nulls()
        .with_columns(
            pl.col("Country_Origin").map_elements(lambda x: COUNTRY_TRANSLATION.get(x, x), return_dtype=pl.Utf8).alias("Country_pt")
        )
    )

    if radar_df.is_empty():
        st.info("Sem dados para o gráfico radar.")
    else:
        # Normalize each metric to 0-100
        metrics = ["revenue", "rating", "movies"]
        metric_labels = ["Bilheteria", "Rating", "Filmes"]

        normalized = radar_df.clone()
        for m in metrics:
            col_max = normalized[m].max()
            if col_max and col_max != 0:
                if m == "rating":
                    normalized = normalized.with_columns(
                        (pl.col(m) / 10 * 100).alias(m)
                    )
                else:
                    normalized = normalized.with_columns(
                        (pl.col(m) / col_max * 100).alias(m)
                    )

        indicator = [{"name": label, "max": 100} for label in metric_labels]

        series_data = []
        for row in normalized.to_dicts():
            series_data.append(
                {"name": row["Country_pt"], "value": [round(row[m], 1) for m in metrics]}
            )

        radar_opts = {
            "title": {"text": "Perfis por País", "left": "center"},
            "tooltip": {"trigger": "item"},
            "legend": {
                "bottom": "0",
                "type": "scroll",
                "data": [d["name"] for d in series_data],
            },
            "radar": {
                "indicator": indicator,
                "center": ["50%", "50%"],
                "radius": "60%",
            },
            "series": [
                {"type": "radar", "data": series_data, "areaStyle": {"opacity": 0.1}}
            ],
        }
        st_echarts(options=radar_opts, height="450px", key="radar", theme="streamlit")

with row3_3:
    # Top 5 Gêneros por Bilheteria (barra horizontal empilhada)
    exploded_top5 = (
        current_df
        .with_columns(
            pl.col("Genre")
            .fill_null("")
            .str.replace_all(r"\|", ", ")
            .str.split(", ")
            .alias("Genre_list"),
            pl.col("Country_Origin")
            .fill_null("")
            .str.replace_all(r"\|", ", ")
            .str.split(", ")
            .alias("Country_list")
        )
        .explode("Genre_list")
        .explode("Country_list")
        .with_columns(
            pl.col("Genre_list").alias("Genre"),
            pl.col("Country_list").alias("Country_Origin"),
        )
        .filter(
            (pl.col("Genre") != "")
            & (pl.col("Genre") != "Animation")
            & (pl.col("Country_Origin") != "")
        )
    )
    top5 = (
        exploded_top5.group_by("Genre")
        .agg(pl.col("Box_Office_Million_USD").sum().alias("total"))
        .sort("total", descending=True)
        .head(5)
    )
    top5_names = top5["Genre"].to_list()
    top5_names_pt = [GENRE_TRANSLATION.get(g, g) for g in top5_names]

    if not top5_names:
        st.info("Sem dados para o gráfico Top 5.")
    else:
        stacked_df = (
            exploded_top5.filter(pl.col("Genre").is_in(top5_names))
            .group_by("Genre", "Country_Origin")
            .agg(pl.col("Box_Office_Million_USD").sum().alias("sales"))
        )
        all_markets = sorted(
            [m for m in stacked_df["Country_Origin"].unique().to_list() if m is not None]
        )
        all_markets_pt = [COUNTRY_TRANSLATION.get(m, m) for m in all_markets]
        top5_series = []
        for i, mkt in enumerate(all_markets):
            mkt_data = []
            for sc in top5_names:
                val = stacked_df.filter(
                    (pl.col("Genre") == sc) & (pl.col("Country_Origin") == mkt)
                )["sales"]
                mkt_data.append(round(val[0], 2) if not val.is_empty() else 0)
            top5_series.append(
                {
                    "name": all_markets_pt[i],
                    "type": "bar",
                    "stack": "total",
                    "emphasis": {"focus": "series"},
                    "data": mkt_data[::-1],
                }
            )

        top5_opts = {
            "title": {"text": "Top 5: Bilheteria por País", "left": "center"},
            "tooltip": {"trigger": "axis", "axisPointer": {"type": "shadow"}},
            "legend": {"bottom": "0", "type": "scroll", "textStyle": {"fontSize": 10}},
            "grid": {
                "left": "3%",
                "right": "4%",
                "bottom": "15%",
                "containLabel": True,
            },
            "xAxis": {"type": "value"},
            "yAxis": {"type": "category", "data": top5_names_pt[::-1]},
            "series": top5_series,
        }
        st_echarts(
            options=top5_opts, height="450px", key="top5_stacked_bar", theme="streamlit"
        )


# ==========================================
# ROW 4: "Deep Dive" with @st.fragment
# ==========================================
@st.fragment
def drill_down_section():
    left, right = st.columns(2)

    with left:
        # Scatter: x=avg_discount%, y=profit_margin%, size=revenue per sub-category
        sc_df = (
            current_df.filter(pl.col("Genre") != "Animation")
            .group_by("Genre")
            .agg(
                pl.col("TMDB_Rating").mean().alias("avg_rating"),
                pl.col("Box_Office_Million_USD").sum().alias("revenue"),
            )
            .drop_nulls()
            .sort("Genre")
            .with_columns(
                pl.col("Genre").map_elements(lambda x: GENRE_TRANSLATION.get(x, x), return_dtype=pl.Utf8).alias("Genre_pt")
            )
        )

        if sc_df.is_empty():
            result = {"selection": {"point_indices": []}}
            scatter_data = []
            st.info("Sem dados para o gráfico de dispersão.")
        else:
            scatter_data = []
            for row in sc_df.to_dicts():
                scatter_data.append(
                    [
                        round(row["avg_rating"], 1),
                        round(row["revenue"], 0),
                        row["Genre_pt"],
                    ]
                )

            rev_max = sc_df["revenue"].max() or 1

            scatter_opts = {
                "animation": False,
                "title": {"text": "Rating vs Bilheteria por Gênero", "left": "center"},
                "tooltip": {
                    "trigger": "item",
                    "formatter": JsCode(
                        "function(p){"
                        "var v=p.value;"
                        "return v[2]+'<br/>Rating: '+v[0]+'<br/>Bilheteria: $'+v[1].toLocaleString()+'M';"
                        "}"
                    ),
                },
                "xAxis": {"name": "Rating Médio", "type": "value"},
                "yAxis": {"name": "Bilheteria Total (M USD)", "type": "value"},
                "visualMap": {
                    "show": False,
                    "dimension": 1,
                    "min": 0,
                    "max": float(rev_max),
                    "inRange": {"symbolSize": [10, 50]},
                },
                "series": [
                    {
                        "type": "scatter",
                        "data": scatter_data,
                        "itemStyle": {"opacity": 0.7},
                        "emphasis": {
                            "itemStyle": {"borderColor": "#333", "borderWidth": 2}
                        },
                    }
                ],
            }
            result = st_echarts(
                options=scatter_opts,
                height="450px",
                key="drill_scatter",
                theme="streamlit",
                on_select="rerun",
                selection_mode="points",
            )

    with right:
        indices = result["selection"].get("point_indices", [])
        if indices and scatter_data:
            clicked_name = scatter_data[indices[0]][2]
            clicked_name_en = REVERSE_GENRE_TRANSLATION.get(clicked_name, clicked_name)
            st.markdown(f"**Mostrando tendência anual para: {clicked_name}**")

            detail_df = current_df.filter(pl.col("Genre") == clicked_name_en)
            monthly = (
                detail_df.group_by("Release_Year")
                .agg(
                    pl.col("Box_Office_Million_USD").sum().alias("revenue"),
                    pl.col("TMDB_Rating").mean().alias("rating"),
                )
                .sort("Release_Year")
                .fill_null(0)
            )

            if monthly.is_empty():
                st.info("Sem dados para este gênero.")
            else:
                month_labels = monthly["Release_Year"].to_list()
                detail_opts = {
                    "title": {
                        "text": f"{clicked_name} — Tendência Anual",
                        "left": "center",
                    },
                    "tooltip": {
                        "trigger": "axis",
                        "valueFormatter": JsCode(
                            "function(v){return '$'+Math.round(v).toLocaleString()+'M'}"
                        ),
                    },
                    "legend": {"bottom": "0"},
                    "xAxis": {"type": "category", "data": month_labels},
                    "yAxis": [
                        {"type": "value", "name": "Bilheteria (M USD)"},
                        {"type": "value", "name": "Rating"},
                    ],
                    "grid": {"bottom": "15%"},
                    "series": [
                        {
                            "name": "Bilheteria",
                            "type": "bar",
                            "data": monthly["revenue"].to_list(),
                        },
                        {
                            "name": "Rating",
                            "type": "line",
                            "yAxisIndex": 1,
                            "smooth": True,
                            "data": monthly["rating"].to_list(),
                        },
                    ],
                }
                st_echarts(
                    options=detail_opts,
                    height="450px",
                    key="drill_detail",
                    theme="streamlit",
                )
        else:
            st.info(
                "Clique em uma bolha para ver a tendência anual.",
                icon=":material/touch_app:",
            )


with st.container(border=True):
    st.subheader(":material/touch_app: Análise Detalhada — Clique para Explorar")
    st.caption(
        
        "Clicar em uma bolha renderiza novamente apenas esta seção, não a página inteira."
    )
    drill_down_section()

