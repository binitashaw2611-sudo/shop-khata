# memory.py: the only file that talks to Geniffy (server side)
from dotenv import load_dotenv
load_dotenv()  # reads GENIFFY_API_KEY from .env before the client is created

from geniffy import Geniffy

client = Geniffy()  # reads GENIFFY_API_KEY from the environment


def space_for(shop_id: str):
    # one isolated memory per shop
    return client.space(f"shop_{shop_id}")


def recall(shop_id: str, cue: str) -> str:
    # fast recap before the AI drafts an order
    notes = space_for(shop_id).briefing(cue=cue)
    return notes or "Nothing is known about this shop's customers yet."


def remember(shop_id: str, text: str) -> None:
    # save what the shop owner or customer actually said
    space_for(shop_id).memories.add(text)