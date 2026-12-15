import os

from classes.cart import Cart
from classes.menu_option import MenuOption
from classes.pos_input_mode import POSInputMode
from components.action_selection import action_selection
from components.coupons_table import coupons_table
from components.empty import empty
from components.tabs import tabs
from modules.pos.products import pos_products
from modules.pos.promotions import pos_promotions
from utils.admin.get_coupons import get_coupons
from utils.admin.get_products import get_products
from utils.terminal import clear_screen


def pos_coupons(cart: Cart, input_mode: POSInputMode | None = POSInputMode.PAGE_CONTENT):
    coupons = get_coupons()
    products = get_products()

    tab_options = [
        MenuOption('Produkty', lambda: pos_products(cart, POSInputMode.PAGE_CONTENT)),
        MenuOption('Promocje', lambda: pos_promotions(cart, POSInputMode.PAGE_CONTENT)),
        MenuOption('Kody rabatowe', lambda: pos_coupons(cart, POSInputMode.PAGE_CONTENT), selected=True)
    ]

    page_options: list[MenuOption] = []
    if coupons:
        for coupon in coupons:
            page_options.append(MenuOption(
                coupon['name'],
                lambda coupon=coupon: cart.use_coupon(coupon),
                should_rerender=True,
                hidden_from_list=True
            ))

    page_options.append(MenuOption(
        '<- Wróć',
        lambda: pos_coupons(cart, POSInputMode.TABS),
        is_return=True,
        hidden_from_list=True
    ))

    error_message: str | None = None

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()
        tabs(tab_options)

        if coupons:
            selected_coupon = cart.get_coupon()
            coupons_table(
                coupons,
                products or [],
                3,
                selected=[selected_coupon] if selected_coupon else None
            )
        else:
            empty(
                3,
                "Nie ma jeszcze żadnego kuponu rabatowego. Skontaktuj się z właścicielem sklepu, aby dodał nowe"
            )

        size_source = {
            POSInputMode.TABS: tab_options,
            POSInputMode.PAGE_CONTENT: page_options
        }.get(input_mode)

        selected_option, error_message = action_selection(
            size_source,
            rows,
            'Podaj numer kuponu z tabeli lub wpisz :q, aby wrócić' if input_mode is POSInputMode.PAGE_CONTENT else 'Wybierz opcję:',
            error_message,
            visible_options_only=True,
            show_available_options=False
        )

        if selected_option:
            selected_option.execute()
            if not selected_option.should_rerender:
                break
