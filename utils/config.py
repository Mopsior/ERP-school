# these paths are relative to main.py file,
user_list_file_path = 'db/users_list.json'
products_list_file_path = 'db/products.json'
promotions_list_file_path = 'db/promotions.json'
coupons_list_file_path = 'db/coupons.json'
required_numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
required_symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '=', '_', '+', '~', '[', ']', '{', '}', ';', ':', '"', '\'', '\\', '|' ,'<', '>', ',', '.', '/', '?']
# optional settings. Set to None if you want to disable it
min_product_price: float | None = 10
max_product_price: float | None = 999.99
# receipt settings
shop_name = 'SKLEP "ELEKTRONIK"'
shop_description: str | None = "Sklep wielobranżowy w CKZiU nr 2 Elektronik"
shop_address: str | None = "Staszica 2, 65-175 Zielona Góra"
receipt_width = 60