# Movie dataset with keywords (you can expand this)
movies = {
    "Inception": "sci-fi thriller mind-bending dream",
    "Titanic": "romance drama tragedy ship",
    "Avengers": "action superhero sci-fi marvel",
    "The Notebook": "romance drama love",
    "Interstellar": "sci-fi space drama time",
    "Iron Man": "action superhero technology marvel",
    "Joker": "drama crime thriller dark",
    "Frozen": "animation family fantasy musical",
}

def recommend(movie_name):
    movie_name = movie_name.strip().title()  # Format input
    if movie_name not in movies:
        return "Movie not found in database."

    target_desc = movies[movie_name].split()
    scores = {}

    # Compare with every other movie
    for title, desc in movies.items():
        if title == movie_name:
            continue
        common_words = set(target_desc).intersection(desc.split())
        scores[title] = len(common_words)

    # Sort by highest score
    recommendations = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    result = [title for title, score in recommendations if score > 0]

    if result:
        return result
    else:
        return "No similar movies found."

# ------------------- MAIN PROGRAM -------------------

print("🎬 Welcome to the Movie Recommendation System 🎬")
user_movie = input("Enter a movie you like: ")

print("\nRecommended movies for you:")
print(recommend(user_movie))