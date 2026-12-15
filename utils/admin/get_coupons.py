import json
import os

from classes.coupon import Coupon
from utils.admin.get_coupons_list_path import get_coupons_list_path
from utils.terminal import move_cursor, write


def get_coupons() -> list[Coupon] | None:
    list_path = get_coupons_list_path()
    columns, rows = os.get_terminal_size()

    try:
        with open(list_path, "r", encoding="utf-8") as f:
            coupons: list[Coupon] = json.load(f)
            return coupons
    except (FileNotFoundError, json.JSONDecodeError):
        move_cursor(columns - 2)
        write("BŁĄD: Nie można otworzyć pliku z kuponami rabatowymi")
        move_cursor(columns - 1)
        write("Uruchom program ponownie, aby naprawić błąd")
