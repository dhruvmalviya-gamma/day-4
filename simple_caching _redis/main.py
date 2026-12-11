import json
import time

import redis
from fastapi import FastAPI, HTTPException

app = FastAPI()

cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
)


database = {
    1: {"id": 1, "name": "Laptop", "price": 50000},
    2: {"id": 2, "name": "Mobile", "price": 20000},
}


@app.get("/products/{product_id}")
def get_product(product_id: int):

    key = f"product:{product_id}"

    
    cached_data = cache.get(key)

    if cached_data is not None:
        return {
            "source": "cache",
            "data": json.loads(cached_data),
        }

    
    time.sleep(2)

    product = database.get(product_id)

    if product is None:
        raise HTTPException(404, "Product not found")

   
    cache.setex(key, 60, json.dumps(product))

    return {
        "source": "database",
        "data": product,
    }
    
@app.put("/products/{product_id}")
def update_product(product_id: int, price: int):

    product = database.get(product_id)

    if product is None:
        raise HTTPException(404, "Product not found")

    # Update database
    product["price"] = price

    # Invalidate cache
    cache.delete(f"product:{product_id}")

    return product