import polars as pl

df = pl.read_csv('animation_movies_enriched_1878_2029.csv')

# Process genres to get unique single genres
genres_exploded = (
    df.select("Genre")
    .drop_nulls()
    .with_columns(
        pl.col("Genre")
        .str.replace_all("|", ",")  # Replace pipes with commas
        .str.split(",")
    )
    .explode("Genre")
    .with_columns(pl.col("Genre").str.strip_chars())  # Remove whitespace
    .filter(pl.col("Genre") != "")  # Remove empty strings
)

unique_genres = sorted(genres_exploded["Genre"].unique().to_list())

print(f"Total de gêneros únicos: {len(unique_genres)}")
print("\nGêneros encontrados:")
for genre in unique_genres:
    print(f"  - {genre}")
