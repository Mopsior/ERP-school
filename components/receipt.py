import os

from classes.product import Product
from utils.terminal import clear_screen, move_cursor, write


def receipt(products: list[Product]):
    clear_screen()
    columns, rows = os.get_terminal_size()
    move_cursor(1)
    write("Zakupy:")
    move_cursor(rows)
