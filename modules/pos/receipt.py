from datetime import datetime
import os

import math

from classes.product import Product
from classes.coupon import Coupon
from classes.promotion import Promotion
from utils.chars import horizontal_line
from utils.config import receipt_width, shop_name, shop_description, shop_address
from utils.terminal import clear_screen, move_cursor, write
from utils.text_center_position import text_center_position


def receipt(
        products: list[Product],
        promotion: Promotion | None = None,
        coupon: Coupon | None = None,
        coupon_discount: float = 0
):
    clear_screen()
    actual_row = 2
    divider = horizontal_line*receipt_width

    shop_name_center_position = text_center_position(shop_name, receipt_width)
    move_cursor(actual_row, shop_name_center_position)
    write(shop_name)

    if shop_description:
        actual_row += 1
        shop_description_center_position = text_center_position(shop_description, receipt_width)
        move_cursor(actual_row, shop_description_center_position)
        write(shop_description)

    if shop_address:
        actual_row += 1
        shop_address_center_position = text_center_position(shop_address, receipt_width)
        move_cursor(actual_row, shop_address_center_position)
        write(shop_address)

    actual_row += 2
    move_cursor(actual_row)
    write(divider)

    total_price: float = 0

    actual_row += 1
    for product in products:
        price = f"{product['price']:.2f} zł"
        max_name_width = receipt_width - len(price) + 1
        name = product['name']
        if len(name) > max_name_width:
            too_long_len = (len(name) - max_name_width) + 5
            name = name[:-too_long_len] + '...'
        move_cursor(actual_row)
        write(name)
        move_cursor(actual_row, max_name_width)
        write(price)
        actual_row += 1
        total_price += product['price']

    if coupon:
        move_cursor(actual_row)
        write(divider)
        actual_row += 1
        discount = f"-{coupon_discount:.2f} zł"
        max_name_width = receipt_width - len(discount) + 1
        name = f"Kupon: {coupon['name']}"
        if len(name) > max_name_width:
            too_long_len = (len(name) - max_name_width) + 5
            name = name[:-too_long_len] + '...'
        move_cursor(actual_row)
        write(name)
        move_cursor(actual_row, max_name_width)
        write(discount)
        total_price -= coupon_discount
        actual_row += 1

    if promotion:
        move_cursor(actual_row)
        write(divider)
        actual_row += 1
        percentage = f"-{promotion['percentage']:.2f} %"
        max_name_width = receipt_width - len(percentage) + 1
        name = f"Promocja: {promotion['name']}"
        if len(name) > max_name_width:
            too_long_len = (len(name) - max_name_width) + 5
            name = name[:-too_long_len] + '...'
        move_cursor(actual_row)
        write(name)
        move_cursor(actual_row, max_name_width)
        write(percentage)

        actual_row += 1
        move_cursor(actual_row)
        write("Łącznie (przed promocją):")
        total_str = f"{total_price:.2f} zł"
        move_cursor(actual_row, receipt_width - len(total_str) + 1)
        write(total_str)
        total_price -= total_price * (promotion['percentage'] / 100)
        actual_row += 1

    move_cursor(actual_row)
    write(divider)

    actual_row += 1
    move_cursor(actual_row)
    total_str = f"{total_price:.2f} zł"
    write("SUMA:")
    move_cursor(actual_row, receipt_width - len(total_str) + 1)
    write(total_str)

    actual_row += 2
    timestamp = f"Data: {datetime.today().strftime('%d.%m.%Y %H:%M:%S')}"
    move_cursor(actual_row, receipt_width - len(timestamp) + 1)
    write(timestamp)
    columns, rows = os.get_terminal_size()
    move_cursor(rows)