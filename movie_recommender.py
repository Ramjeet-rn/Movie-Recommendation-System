import pandas as pd

movies = {
    "Movie": ["Inception", "Interstellar", "The Dark Knight", "Avatar"],
    "Genre": ["Sci-Fi", "Sci-Fi", "Action", "Sci-Fi"]
}

df = pd.DataFrame(movies)

print("Recommended Movies:")
print(df["Movie"])
