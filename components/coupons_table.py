from classes.coupon import Coupon
from classes.product import Product
from classes.table_column import Column
from components.render_table import render_table


def coupons_table(
        data: list[Coupon],
        products: list[Product],
        starting_row: int,
        selected: list[Coupon] | None = None
):
    def row_for(coupon: Coupon) -> dict:
        product_id = coupon["product_id"]
        product_name = (
            products[product_id]["name"]
            if 0 <= product_id < len(products)
            else "Nieznany produkt"
        )
        return {**coupon, "product_name": product_name}

    columns = [
        Column(header="PRODUKT", key="product_name", width=16),
        Column(
            header="RABAT",
            key="percentage",
            numbers_with_precision=False,
            decorator=" %",
            width=9
        )
    ]

    render_table(
        data=[row_for(coupon) for coupon in data],
        starting_row=starting_row,
        left_header="KOD RABATOWY",
        left_key="name",
        columns=columns,
        selected=[row_for(coupon) for coupon in selected] if selected else None
    )
