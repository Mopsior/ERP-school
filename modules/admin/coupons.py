import os

from classes.input_mode import AdminInputMode
from classes.menu_option import MenuOption
from components.action_selection import action_selection
from components.coupons_table import coupons_table
from components.empty import empty
from components.tabs import tabs
from modules.admin.products import products_list
from utils.admin.get_coupons import get_coupons
from utils.admin.get_products import get_products
from utils.terminal import clear_screen


def coupons_list(input_mode: AdminInputMode | None = AdminInputMode.SELECTING):
    from modules.admin.admin import admin
    from modules.admin.create_coupon import create_coupon
    from modules.admin.promotions import promotions_list
    from modules.admin.coupon_details import coupon_details

    coupons = get_coupons()
    products = get_products()

    input_mode_options = [
        MenuOption('Zakładkę', lambda: coupons_list(AdminInputMode.TABS)),
        MenuOption('Kupon rabatowy', lambda: coupons_list(AdminInputMode.PAGE_CONTENT))
    ]

    tab_options = [
        MenuOption('Użytkownicy', admin),
        MenuOption('Produkty', products_list),
        MenuOption('Promocje', promotions_list),
        MenuOption('Kupony rabatowe', coupons_list, selected=True),
        MenuOption('<- Wróć', coupons_list, hidden_from_tabs=True, is_return=True)
    ]

    page_options: list[MenuOption] = []
    if coupons:
        for i, coupon in enumerate(coupons):
            page_options.append(MenuOption(coupon['name'], lambda i=i: coupon_details(i)))

    if products:
        page_options.append(MenuOption('+ Dodaj kupon rabatowy', create_coupon))
    page_options.append(MenuOption('<- Wróć', products_list, is_return=True))

    error_message: str | None = None

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()
        tabs(tab_options)

        if coupons:
            coupons_table(coupons, products or [], 3)
        else:
            empty(
                3,
                "Dodaj najpierw produkt, aby utworzyć kupon rabatowy"
                if not products else
                "Nie ma jeszcze żadnego kuponu rabatowego. Stwórz pierwszy z opcji poniżej"
            )

        size_source = {
            AdminInputMode.SELECTING: input_mode_options,
            AdminInputMode.TABS: tab_options,
            AdminInputMode.PAGE_CONTENT: page_options
        }.get(input_mode)

        selected_option, error_message = action_selection(
            size_source, rows, 'Wybierz:', error_message
        )
        if selected_option:
            selected_option.execute()
            break
