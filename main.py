
from recommender.outfits_recommender import OutfitsRecommender

def main():
    recommender = OutfitsRecommender("data/outfits.csv")
    print("Recommendations for color='Red', occasion='Party':")
    print(recommender.recommend(color='Red', occasion='Party'))

if __name__ == "__main__":
    main()
