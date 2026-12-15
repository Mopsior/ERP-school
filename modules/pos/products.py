import os

from classes.cart import Cart
from classes.menu_option import MenuOption
from classes.pos_input_mode import POSInputMode
from components.action_selection import action_selection
from components.empty import empty
from components.products_table import products_table
from modules.pos.receipt import receipt
from components.tabs import tabs
from utils.admin.get_products import get_products
from utils.terminal import clear_screen


def pos_products(cart: Cart, input_mode: POSInputMode | None = POSInputMode.SELECTING):
    from modules.pos.promotions import pos_promotions
    from modules.pos.coupons import pos_coupons

    products = get_products()

    input_mode_options = [
        MenuOption('Zakładkę', lambda: pos_products(cart, POSInputMode.TABS)),
        MenuOption('Produkt', lambda: pos_products(cart, POSInputMode.PAGE_CONTENT))
    ]

    tab_options = [
        MenuOption('Produkty', lambda: pos_products(cart), selected=True),
        MenuOption('Promocje', lambda: pos_promotions(cart)),
        MenuOption('Kody rabatowe', lambda: pos_coupons(cart)),
        MenuOption('<- Wróć', lambda: pos_products(cart), hidden_from_tabs=True, is_return=True)
    ]

    page_options: list[MenuOption] = []

    if products:
        for product_id, product in enumerate(products):
            page_options.append(MenuOption(
                product['name'],
                lambda product=product, product_id=product_id: cart.toggle_product(product, product_id),
                should_rerender=True,
                hidden_from_list=True
           ))

    page_options.append(MenuOption(
        '<- Wróć',
        lambda: pos_products(cart),
        is_return=True,
        hidden_from_list=True
    ))

    page_options.append(MenuOption(
        'Koniec',
        lambda: receipt(
            cart.get_products(),
            cart.get_promotion(),
            cart.get_coupon(),
            cart.get_coupon_discount()
        ),
        hidden_from_list=True,
        custom_evoke='koniec'
    ))

    error_message: str | None = None

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()

        tabs(tab_options)

        if products:
            summary_price = cart.get_summary_price()
            promotion = cart.get_promotion()
            coupon_percentage = cart.get_applicable_coupon_percentage()
            products_table(
                products,
                3,
                selected=cart.get_products(),
                summary=f"{summary_price:.2f} zł" if summary_price is not None else None,
                promotion=promotion['percentage'] if promotion else None,
                coupon=coupon_percentage
            )
        else:
            empty(3, "Nie ma jeszcze żadnego produktu. Skontaktuj się z właścicielem sklepu, aby dodał nowe")

        size_source = {
            POSInputMode.SELECTING: input_mode_options,
            POSInputMode.TABS: tab_options,
            POSInputMode.PAGE_CONTENT: page_options
        }.get(input_mode)

        selected_option, error_message = action_selection(
            size_source,
            rows,
            [
                'Podaj numer produktu z tabeli lub wybierz opcję:',
                "Wpisz :q, aby wrócić albo koniec, aby zakończyć zakup"
            ] if input_mode is POSInputMode.PAGE_CONTENT else 'Wybierz opcję:',
            error_message,
            visible_options_only=True,
            show_available_options=False
        )

        if selected_option:
            selected_option.execute()
            if not selected_option.should_rerender: break