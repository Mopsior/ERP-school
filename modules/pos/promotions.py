import os

from classes.cart import Cart
from classes.menu_option import MenuOption
from classes.pos_input_mode import POSInputMode
from classes.promotion_table_variant import PromotionTableVariant
from components.action_selection import action_selection
from components.empty import empty
from components.promotions_table import promotions_table
from components.tabs import tabs
from modules.pos.products import pos_products
from utils.admin.get_promotions import get_promotions
from utils.terminal import clear_screen


def pos_promotions(cart: Cart, input_mode: POSInputMode | None = POSInputMode.SELECTING):
    promotions = get_promotions()

    input_mode_options = [
        MenuOption('Zakładkę', lambda: pos_promotions(cart, POSInputMode.TABS)),
        MenuOption('Promocje', lambda: pos_promotions(cart, POSInputMode.PAGE_CONTENT))
    ]

    tab_options = [
        MenuOption('Produkty', lambda: pos_products(cart)),
        MenuOption('Promocje', lambda: pos_promotions(cart), selected=True),
        MenuOption('Kody rabatowe', lambda: pos_products(cart)),
        MenuOption('<- Wróć', lambda: pos_promotions(cart), hidden_from_tabs=True, is_return=True)
    ]

    page_options: list[MenuOption] = []

    if promotions:
        for promotion in promotions:
            page_options.append(MenuOption(
                promotion['name'],
                lambda promotion=promotion: cart.use_promotion(promotion),
                should_rerender=True,
                hidden_from_list=True
            ))

    page_options.append(MenuOption('<- Wróć', lambda: pos_promotions(cart), is_return=True, hidden_from_list=True))

    error_message: str | None = None

    while True:
        clear_screen()
        columns, rows = os.get_terminal_size()

        tabs(tab_options)

        if promotions:
            selected_promotion = cart.get_promotion()
            promotions_table(promotions, 3, selected=[selected_promotion] if selected_promotion else None, variant=PromotionTableVariant.POS)
        else:
            empty(3, "Nie ma jeszcze żadnej promocji. Skontaktuj się z właścicielem sklepu, aby dodał nowe")

        size_source = {
            POSInputMode.SELECTING: input_mode_options,
            POSInputMode.TABS: tab_options,
            POSInputMode.PAGE_CONTENT: page_options
        }.get(input_mode)


        selected_option, error_message = action_selection(
            size_source,
            rows,
            'Podaj numer produktu z tabeli lub wpisz :q, aby wrócić' if input_mode is POSInputMode.PAGE_CONTENT else 'Wybierz opcję:',
            error_message,
            visible_options_only=True,
            show_available_options=False
        )

        if selected_option:
            selected_option.execute()
            if not selected_option.should_rerender: break