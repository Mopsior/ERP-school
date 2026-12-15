import json

from classes.input_mode import AdminInputMode
from utils.admin.get_coupons import get_coupons
from utils.admin.get_coupons_list_path import get_coupons_list_path
from utils.admin.get_products import get_products
from utils.admin.get_products_list_path import get_products_list_path


def remove_product(product_id: int) -> None:
    from modules.admin.products import products_list

    products = get_products()
    if not products: raise FileNotFoundError

    coupons = get_coupons()
    if coupons is None:
        raise FileNotFoundError("Nie można zsynchronizować kuponów z listą produktów")

    list_path = get_products_list_path()

    products.pop(product_id)

    coupons = [
        {**coupon, "product_id": coupon["product_id"] - 1}
        if coupon["product_id"] > product_id else coupon
        for coupon in coupons
        if coupon["product_id"] != product_id
    ]
    with open(get_coupons_list_path(), "w", encoding="utf-8") as f:
        json.dump(coupons, f, indent=4, ensure_ascii=False)

    with open(list_path, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=4, ensure_ascii=False)

    products_list(AdminInputMode.PAGE_CONTENT)
    return