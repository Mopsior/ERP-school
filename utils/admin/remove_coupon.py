import json

from classes.input_mode import AdminInputMode
from utils.admin.get_coupons import get_coupons
from utils.admin.get_coupons_list_path import get_coupons_list_path


def remove_coupon(coupon_id: int) -> None:
    from modules.admin.coupons import coupons_list

    coupons = get_coupons()
    if not coupons:
        raise FileNotFoundError("Nie ma kuponu do usunięcia")

    coupons.pop(coupon_id)
    with open(get_coupons_list_path(), "w", encoding="utf-8") as f:
        json.dump(coupons, f, indent=4, ensure_ascii=False)

    coupons_list(AdminInputMode.PAGE_CONTENT)
