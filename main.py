from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="DevOps Project API")

# "Base de données" en mémoire (une simple liste)
items = []


class Item(BaseModel):
    name: str
    price: float


@app.get("/health")
def health():
    """Kubernetes appellera cette route pour savoir si l'app est vivante."""
    return {"status": "ok"}


@app.get("/items")
def list_items():
    return items


@app.post("/items", status_code=201)
def create_item(item: Item):
    items.append(item.model_dump())
    return item


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]