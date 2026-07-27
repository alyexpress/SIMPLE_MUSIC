from pprint import pprint
from app.parser import HitmoNet

hitmo = HitmoNet()

pprint(hitmo.tracks_by_name("ksb", limit=5))