from classes.product import Product
from utils.admin.promotion_inputs import promotion_percentage_input


def coupon_name_input(default_value: str | None = None) -> str:
    user_input = input().strip()
    user_input = default_value if default_value is not None and not user_input else user_input

    if len(user_input) <= 0:
        raise TypeError("Nazwa kuponu jest za krótka")

    if len(user_input) > 64:
        raise TypeError("Nazwa kuponu jest za długa")

    return user_input


def coupon_product_id_input(
        products: list[Product],
        default_value: int | None = None
) -> int:
    user_input = input().strip()

    if not user_input and default_value is not None:
        if default_value < 0 or default_value >= len(products):
            raise ValueError("Wybrany wcześniej produkt już nie istnieje. Wybierz inny produkt")
        return default_value

    try:
        product_id = int(user_input) - 1
    except ValueError:
        raise TypeError("Wprowadź numer produktu z tabeli")

    if product_id < 0 or product_id >= len(products):
        raise ValueError(f"Nie ma produktu o numerze {product_id + 1}")

    return product_id
