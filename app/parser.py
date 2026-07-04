from requests import get
from bs4 import BeautifulSoup

from app.utils import save_netfile
from config import MUSIC_DIR, COVER_DIR


# Special class for parser response
class Response(dict):
    def __init__(self, status_code:int, dictionary:dict=None):
        super().__init__({} if dictionary is None else dictionary)
        self.status_code = status_code

    def __eq__(self, other: int):
        return self.status_code == other


class HitmoNet:

    def __init__(self, url=None):
        self.URL = "https://music.hitmo.net" if url is None else url

    def track_by_id(self, id:int) -> Response:

        # Get response from requests library
        response = get(f"{self.URL}/track/{id}")
        if response.status_code != 200:
            return Response(response.status_code)

        # Get needed data from requests response
        mp3 = response.text.split("https://d1")[1].split(".mp3")[0]
        soup = BeautifulSoup(response.text, "html.parser")
        info = soup.select_one("div.__adv_card_track")
        name = info.select_one("h1.__adv_name")
        band = info.select_one("a.__adv_artist")
        cover = info.select_one('img')
        text = soup.select_one("pre")

        # Save on disk cover & .mp3 file
        mp3 = save_netfile(f"https://d1{mp3}.mp3", MUSIC_DIR, id)
        cover = save_netfile(cover["src"] if cover is not None
                             else None, COVER_DIR, id)

        # Return grouping data by Response class
        return Response(200, {
            "id": id, "mp3": mp3, "cover": cover,
            "name": name.text.strip() if name is not None else None,
            "band": band.text.strip() if band is not None else None,
            "band_id": (int(band["href"].split("/")[-1])
                        if band is not None else None),
            "text": text.text if text is not None else None
        })