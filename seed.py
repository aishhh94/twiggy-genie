import json
from pathlib import Path
from sqlalchemy import func, insert, select
from db import Base, SessionLocal, engine
from models import Dish, Restaurant

DATA = Path(__file__).parent / "data"

def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

def count(session, model):
    return session.scalar(select(func.count()).select_from(model))

Base.metadata.create_all(engine)
with SessionLocal() as s:
    if count(s, Restaurant) == 0:
        s.execute(insert(Restaurant), load("restaurants.json"))
        s.execute(insert(Dish), load("dishes.json"))
        s.commit()
    print("restaurants:", count(s, Restaurant), "dishes:", count(s, Dish))
