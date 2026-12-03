from classes.cart import Cart
from modules.pos.products import pos_products


def generate_pos_cart():
    pos_products(Cart())