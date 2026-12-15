import json

from classes.coupon import Coupon
from modules.admin.coupon_details import coupon_details
from utils.admin.get_coupons import get_coupons
from utils.admin.get_coupons_list_path import get_coupons_list_path


def edit_coupon(updated_coupon: Coupon, coupon_id: int) -> None:
    coupons = get_coupons()
    if coupons is None:
        raise FileNotFoundError("Nie można odczytać listy kuponów")

    coupons[coupon_id] = updated_coupon
    with open(get_coupons_list_path(), "w", encoding="utf-8") as f:
        json.dump(coupons, f, indent=4, ensure_ascii=False)

    coupon_details(coupon_id)
