import os

from classes.input_mode import AdminInputMode
from classes.menu_option import MenuOption
from components.action_selection import action_selection
from modules.admin.coupons import coupons_list
from utils.admin.get_coupons import get_coupons
from utils.admin.get_products import get_products
from utils.admin.remove_coupon import remove_coupon
from utils.terminal import clear_screen, move_cursor, write


def coupon_details(coupon_id: int):
    from modules.admin.update_coupon import update_coupon

    coupons = get_coupons()
    products = get_products()
    if not coupons or not products:
        raise FileNotFoundError("Nie można odczytać danych kuponu lub produktu")

    coupon = coupons[coupon_id]
    if coupon["product_id"] < 0 or coupon["product_id"] >= len(products):
        raise IndexError("Kupon wskazuje na nieistniejący produkt")
    product = products[coupon["product_id"]]

    action_options = [
        MenuOption('Edytuj', lambda: update_coupon(coupon_id)),
        MenuOption('Usuń', lambda: remove_coupon(coupon_id)),
        MenuOption('<- Powrót', lambda: coupons_list(AdminInputMode.PAGE_CONTENT))
    ]
    error_message: str | None = None

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()
        move_cursor(1)
        write('Informacje o kuponie rabatowym')
        move_cursor(3)
        write(f'ID:      {coupon_id + 1}')
        move_cursor(4)
        write(f'Nazwa:   {coupon["name"]}')
        move_cursor(5)
        write(f'Produkt: {product["name"]} (ID: {coupon["product_id"] + 1})')
        move_cursor(6)
        write(f'Rabat:   {coupon["percentage"]} %')

        selected_option, error_message = action_selection(
            action_options, rows, 'Wybierz akcję:', error_message
        )
        if selected_option:
            selected_option.execute()
            break
