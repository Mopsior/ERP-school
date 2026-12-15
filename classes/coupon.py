from typing import TypedDict


class Coupon(TypedDict):
    name: str
    product_id: int
    percentage: float
