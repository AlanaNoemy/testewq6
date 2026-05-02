import polars as pl

df = pl.read_csv('animation_movies_enriched_1878_2029.csv')
print("Sample genres:")
print(df['Genre'].head(20).to_list())
print("\nUnique genres (first 50):")
genres_exploded = (
    df.select("Genre")
    .drop_nulls()
    .with_columns(
        pl.col("Genre")
        .str.replace_all("|", ",")
        .str.split(",")
    )
    .explode("Genre")
    .with_columns(pl.col("Genre").str.strip_chars())
    .filter(pl.col("Genre") != "")
)
unique_genres = sorted(genres_exploded["Genre"].unique().to_list())
print(unique_genres[:50])
