import os

from classes.coupon import Coupon
from classes.coupon_input_method import CouponInputMethod
from classes.menu_option import MenuOption
from components.action_selection import action_selection
from components.products_table import products_table
from utils.admin.coupon_inputs import coupon_name_input, coupon_product_id_input
from utils.admin.edit_coupon import edit_coupon
from utils.admin.get_coupons import get_coupons
from utils.admin.get_products import get_products
from utils.admin.promotion_inputs import promotion_percentage_input
from utils.terminal import clear_screen, from_bottom, move_cursor, write


def update_coupon(coupon_id: int):
    coupons = get_coupons()
    products = get_products()
    if coupons is None:
        raise FileNotFoundError("Nie można odczytać listy kuponów")
    if not products:
        raise FileNotFoundError("Nie można edytować kuponu bez produktów")

    coupon = coupons[coupon_id]

    coupon_name: str | None = None
    coupon_product_id: int | None = None
    coupon_percentage: float | None = None
    error_message: str | None = None
    input_method = CouponInputMethod.NAME
    confirmation_options = [
        MenuOption("Zapisz", data=True),
        MenuOption("Anuluj", data=False)
    ]

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()
        move_cursor(1)
        write("Edytuj kupon rabatowy")
        move_cursor(2)
        write("Kliknij Enter, aby zostawić poprzednie wartości")

        if coupon_name:
            move_cursor(4)
            write(f"Nazwa: {coupon_name}")
        if coupon_product_id is not None:
            move_cursor(5)
            write(f"Produkt: {products[coupon_product_id]['name']}")
        if coupon_percentage is not None:
            move_cursor(6)
            write(f"Rabat: {coupon_percentage} %")
        products_table(products, 8)
        if error_message:
            move_cursor(from_bottom(rows, 4))
            write(error_message)

        move_cursor(from_bottom(rows, 1))
        match input_method:
            case CouponInputMethod.NAME:
                write("Wprowadź nazwę kuponu")
                move_cursor(rows)
                write(f'({coupon["name"]}): ')
            case CouponInputMethod.PRODUCT:
                write("Wprowadź numer produktu z tabeli")
                move_cursor(rows)
                write(f'({coupon["product_id"] + 1}): ')
            case CouponInputMethod.PERCENTAGE:
                write("Wprowadź procent rabatu")
                move_cursor(rows)
                write(f'({coupon["percentage"]:.2f}): ')
            case CouponInputMethod.CONFIRMATION:
                pass

        try:
            match input_method:
                case CouponInputMethod.NAME:
                    coupon_name = coupon_name_input(coupon["name"])
                    input_method = CouponInputMethod.PRODUCT
                    continue
                case CouponInputMethod.PRODUCT:
                    coupon_product_id = coupon_product_id_input(
                        products, coupon["product_id"]
                    )
                    input_method = CouponInputMethod.PERCENTAGE
                    continue
                case CouponInputMethod.PERCENTAGE:
                    coupon_percentage = promotion_percentage_input(coupon["percentage"])
                    input_method = CouponInputMethod.CONFIRMATION
                    continue
                case CouponInputMethod.CONFIRMATION:
                    selected_option, error_message = action_selection(
                        confirmation_options, rows, 'Wybierz akcję:', error_message
                    )
                    if selected_option is None:
                        continue
                    if selected_option.data:
                        assert isinstance(coupon_name, str)
                        assert isinstance(coupon_product_id, int)
                        assert isinstance(coupon_percentage, float)
                        new_coupon = Coupon(
                            name=coupon_name,
                            product_id=coupon_product_id,
                            percentage=coupon_percentage
                        )
                        edit_coupon(new_coupon, coupon_id)
                    else:
                        from modules.admin.coupon_details import coupon_details
                        coupon_details(coupon_id)
        except (TypeError, ValueError) as e:
            error_message = str(e)
        else:
            error_message = None
            break
