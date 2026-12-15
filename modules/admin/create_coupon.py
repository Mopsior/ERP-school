import os

from classes.coupon import Coupon
from classes.coupon_input_method import CouponInputMethod
from components.products_table import products_table
from utils.admin.add_coupon import add_coupon
from utils.admin.coupon_inputs import (
    coupon_name_input,
    coupon_product_id_input,
)
from utils.admin.get_products import get_products
from utils.admin.promotion_inputs import promotion_percentage_input
from utils.terminal import clear_screen, from_bottom, move_cursor, write


def create_coupon():
    products = get_products()
    if not products:
        from modules.admin.coupons import coupons_list
        coupons_list()
        return

    coupon_name: str | None = None
    coupon_product_id: int | None = None
    coupon_percentage: float | None = None
    error_message: str | None = None
    input_method = CouponInputMethod.NAME

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()
        move_cursor(1)
        write("Dodaj nowy kupon rabatowy")

        if coupon_name:
            move_cursor(3)
            write(f"Nazwa: {coupon_name}")
        if coupon_product_id is not None:
            move_cursor(4)
            write(f"Produkt: {products[coupon_product_id]['name']}")
        if coupon_percentage is not None:
            move_cursor(5)
            write(f"Rabat: {coupon_percentage} %")
        if input_method is CouponInputMethod.PRODUCT:
            move_cursor(7)
            write("Podgląd produktów:")
            products_table(products, 8)
        if error_message:
            move_cursor(from_bottom(rows, 4))
            write(error_message)

        move_cursor(from_bottom(rows, 1))
        match input_method:
            case CouponInputMethod.NAME:
                write("Wprowadź nazwę kuponu:")
            case CouponInputMethod.PRODUCT:
                write("Wprowadź numer produktu z tabeli:")
            case CouponInputMethod.PERCENTAGE:
                write("Wprowadź procent rabatu:")
        move_cursor(rows)

        try:
            match input_method:
                case CouponInputMethod.NAME:
                    coupon_name = coupon_name_input()
                    input_method = CouponInputMethod.PRODUCT
                    continue
                case CouponInputMethod.PRODUCT:
                    coupon_product_id = coupon_product_id_input(products)
                    input_method = CouponInputMethod.PERCENTAGE
                    continue
                case CouponInputMethod.PERCENTAGE:
                    coupon_percentage = promotion_percentage_input()
                    assert isinstance(coupon_name, str)
                    assert isinstance(coupon_product_id, int)
                    assert isinstance(coupon_percentage, float)
                    new_coupon = Coupon(
                        name=coupon_name,
                        product_id=coupon_product_id,
                        percentage=coupon_percentage
                    )
                    add_coupon(new_coupon)
        except (TypeError, ValueError) as e:
            error_message = str(e)
        else:
            error_message = None
            break
