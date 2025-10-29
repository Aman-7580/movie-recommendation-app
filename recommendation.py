import requests

API_KEY = "9c00dcf16473e119c21e8e7af806e61b"
BASE_URL = "https://api.themoviedb.org/3"

def get_recommendations(movie_name):
    try:
        
        search_url = f"{BASE_URL}/search/movie"
        search_params = {"api_key": API_KEY, "query": movie_name}
        search_response = requests.get(search_url, params=search_params)
        search_data = search_response.json()

        if not search_data or not search_data.get("results"):
            print("⚠️ No results found for:", movie_name)
            return []

        movie_id = search_data["results"][0]["id"]
        print("🎬 Found movie ID:", movie_id)

        recommend_url = f"{BASE_URL}/movie/{movie_id}/recommendations"
        recommend_params = {"api_key": API_KEY}
        recommend_response = requests.get(recommend_url, params=recommend_params)
        recommend_data = recommend_response.json().get("results", [])

        if not recommend_data:
            print("⚠️ No recommendations found. Fetching similar movies...")
            similar_url = f"{BASE_URL}/movie/{movie_id}/similar"
            similar_response = requests.get(similar_url, params={"api_key": API_KEY})
            recommend_data = similar_response.json().get("results", [])

        movies = []
        for movie in recommend_data:
            movies.append({
                "title": movie["title"],
                "overview": movie.get("overview", "No description available."),
                "poster": f"https://image.tmdb.org/t/p/w500{movie['poster_path']}" if movie.get("poster_path") else None,
                "rating": movie.get("vote_average", "N/A")
            })

        print(f"✅ Found {len(movies)} recommendations for {movie_name}")
        return movies[:8]

    except Exception as e:
        print("❌ Error fetching recommendations:", e)
        return []
