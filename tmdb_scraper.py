# Evan Rutledge
# DETAILS ON PROJECT STATISTICS:
# Number of items scraped: 2000
# Number of attributes: 20
# Number of visuals: 4

import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

api_key = "<insert api key>"

movies_list = []
items_scraped = 0

for page in range(1, 101):
    url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={api_key}&page={page}"

    response = requests.get(url)
    data = response.json()

    # Example of results field
    # https://developer.themoviedb.org/docs/search-and-query-for-details
    # Details for each movie
    # https://developer.themoviedb.org/reference/movie-details
    for movie in data["results"]:
        genre_ids = movie["genre_ids"]

        movies_list.append({
            "id": movie["id"],
            "title": movie["title"],
            "release_date": movie["release_date"],
            "vote_average": movie["vote_average"],
            "vote_count": movie["vote_count"],
            "adult": movie["adult"],
            "popularity": movie["popularity"],
            "genre_1": movie["genre_ids"][0],
            "genre_2": movie["genre_ids"][1] if len(genre_ids) > 1 else None,
            "genre_3": movie["genre_ids"][2] if len(genre_ids) > 2 else None,
            "genre_4": movie["genre_ids"][3] if len(genre_ids) > 3 else None,
            "genre_5": movie["genre_ids"][4] if len(genre_ids) > 4 else None,
            "genre_6": movie["genre_ids"][5] if len(genre_ids) > 5 else None,
            "genre_7": movie["genre_ids"][6] if len(genre_ids) > 6 else None,
            "original_language": movie["original_language"],
            "original_title": movie["original_title"],
            "overview": movie["overview"],
            "poster_path": movie["poster_path"],
            "backdrop_path": movie["backdrop_path"],
            "video": movie["video"]
        })

        items_scraped += 1

print(f"Number of items scraped: {items_scraped}")

df = pd.DataFrame(movies_list)
df.to_csv("movies.csv", index=False)

# Converting columns into certain datatypes with Pandas
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.astype.html
df["release_date"] = pd.to_datetime(df["release_date"])
df["release_year"] = df["release_date"].dt.year
df["release_year"] = df["release_year"].astype(int)

df.to_csv("movies_cleaned.csv", index=False)

# GRAPH 1: Genre vs. Popularity
# Shows official list of genres for movies
# https://api.themoviedb.org/3/genre/movie/list
# For iterating over a dictionary
# https://www.geeksforgeeks.org/python/python-dictionary-comprehension/
# https://pandas.pydata.org/docs/reference/api/pandas.Series.map.html
# https://matplotlib.org/3.5.3/api/_as_gen/matplotlib.pyplot.html
genre_url = f"https://api.themoviedb.org/3/genre/movie/list?api_key={api_key}"

genre_data = requests.get(genre_url).json()
genre_dict = {g["id"]: g["name"] for g in genre_data["genres"]}
df["genre_1"] = df["genre_1"].map(genre_dict)

genre_popularity = df.groupby("genre_1")["popularity"].mean()
genre_popularity = genre_popularity.sort_values()

genre_popularity.plot(kind="bar")
plt.xlabel("Genre")
plt.ylabel("Popularity")
plt.title("Average Popularity by Genre")
plt.savefig("genre_popularity.png")
plt.show()

# GRAPH 2: Vote Count vs Rating
# matplotlib scatter plot
# https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html
# https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html
# https://python-graph-gallery.com/scatterplot-with-regression-fit-in-matplotlib/
# Filtering
# https://pandas.pydata.org/docs/user_guide/indexing.html#boolean-indexing
df_filtered = df[df["vote_count"] >= 100]

ax = df_filtered.plot(
    kind="scatter",
    x="vote_count",
    y="vote_average",
    alpha=0.5
)

ax.set_xlabel("Vote Count")
ax.set_ylabel("Average Rating")
ax.set_title("Vote Count vs Rating")
plt.savefig("vote_count_rating.png")
plt.show()

# GRAPH 3: Release Year vs. Popularity
year_count = df.groupby("release_year")["id"].count()
year_popularity = df.groupby("release_year")["popularity"].mean()
year_popularity = year_popularity[year_count >= 10]

year_popularity.plot(kind="line")
plt.xlabel("Release Year")
plt.ylabel("Average Popularity")
plt.title("Average Popularity by Release Year")
plt.savefig("year_popularity.png")
plt.show()

# GRAPH 4: Genre vs Vote Average
# Violin Plot
# https://seaborn.pydata.org/generated/seaborn.violinplot.html
# https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.value_counts.html
top_genres = df["genre_1"].value_counts().head(8).index
df_violin = df[df["genre_1"].isin(top_genres)]

sns.violinplot(
    x=df_violin["genre_1"],
    y=df_violin["vote_average"]
)

plt.xlabel("Genre")
plt.ylabel("Average Rating")
plt.title("Distribution of Ratings by Genre")
plt.savefig("genre_rating.png")
plt.show()