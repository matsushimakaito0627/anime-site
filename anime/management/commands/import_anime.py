import requests
from django.core.management.base import BaseCommand
from anime.models import Anime

GENRE_MAP = {
    "Action": "アクション",
    "Adventure": "冒険",
    "Comedy": "コメディ",
    "Drama": "ドラマ",
    "Fantasy": "ファンタジー",
    "Romance": "恋愛",
    "Sci-Fi": "SF",
}

class Command(BaseCommand):
    help = 'Import anime data from AniList'

    def handle(self, *args, **kwargs):
        query = '''
        query {
          Page(perPage: 20) {
            media(type: ANIME) {
              title {
                romaji
              }
              genres
              coverImage {
                large
              }
            }
          }
        }
        '''

        response = requests.post(
            'https://graphql.anilist.co',
            json={'query': query}
        )

        json_data = response.json()

        anime_list = json_data["data"]["Page"]["media"]

        for anime_data in anime_list:
            title_data = anime_data["title"]
            title_jp = title_data.get("native") or title_data.get("romaji")
            title_en = title_data.get("romaji")

            genres = anime_data.get("genres", [])
            genre_key = genres[0] if genres else "Other"
            category = GENRE_MAP.get(genre_key, "その他")
            
        Anime.objects.get_or_create(
            title=title_jp,
            defaults={
                "title_en": title_en,
                "category": category,
                "category_key": genre_key,
                "image_url": image_url,
            }
        )

        self.stdout.write(self.style.SUCCESS('Import finished'))