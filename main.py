from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel

app = FastAPI()
df = pd.read_csv('products.csv')
df['price'] = df['price'].astype(int)   # numpy.int64 → 파이썬 int


@app.get("/products")
def get_products():
    return df.to_dict(orient='records')


@app.get("/products/search")
def search_products(category: str | None = None, max_price: int | None = None):
    result = df

    if category is not None:
        result = result[result['category'] == category]
    if max_price is not None:
        result = result[result['price'] <= max_price]

    return {
        "count": len(result),
        "items": result.to_dict(orient='records')
    }


class AdInput(BaseModel):
    ad_cost: int
    channel: str = "online"


def predict_sales(ad_cost: int, channel: str) -> float:
    """광고비로 예상 매출 계산 (임시 수식)"""
    base = ad_cost * 1.8 + 50
    if channel == "offline":
        base *= 0.7
    return round(base, 1)


@app.post("/predict")
def predict(data: AdInput):
    result = predict_sales(data.ad_cost, data.channel)
    return {
        "input": data.ad_cost,
        "channel": data.channel,
        "predicted_sales": result
    }