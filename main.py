from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 499.99},
    {"id": 3, "name": "Tablet", "price": 299.99},
]


@app.get("/")
async def root():
    return {"message": "Bienvenue sur mon API FastAPI!"}

@app.get("/items")
def get_items():
    return {"items": products}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in products:
        if item["id"] == item_id:
            return {"item": item}
    return {"error": "Item not found"}

@app.post("/items")
def create_item(item: dict):
    products.append(item)
    return {"message": "Item created", "item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: dict):
    for item in products:
        if item["id"] == item_id:
            item.update(updated_item)
            return {"message": "Item updated", "item": item}
    return {"error": "Item not found"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for item in products:
        if item["id"] == item_id:
            products.remove(item)
            return {"message": "Item deleted"}
    return {"error": "Item not found"}






