from classes.coupon import Coupon
from classes.product import Product
from classes.promotion import Promotion


class Cart:
    def __init__(self):
        self.__products: list[Product] = []
        self.__product_ids: list[int | None] = []
        self.__promotion: Promotion | None = None
        self.__coupon: Coupon | None = None

    def get_products(self) -> list[Product]:
        return self.__products

    def get_promotion(self) -> Promotion | None:
        return self.__promotion

    def get_coupon(self) -> Coupon | None:
        return self.__coupon

    def get_applicable_coupon_percentage(self) -> float | None:
        if (
            self.__coupon
            and self.__coupon['product_id'] in self.__product_ids
        ):
            return self.__coupon['percentage']

        return None

    def get_coupon_discount(self) -> float:
        if not self.__coupon:
            return 0

        for product, product_id in zip(self.__products, self.__product_ids):
            if product_id == self.__coupon['product_id']:
                return product['price'] * (self.__coupon['percentage'] / 100)

        return 0

    def get_summary_price(self) -> float | None:
        if not self.__products: return None
        summary_price: float = 0

        for product in self.__products:
            summary_price += product['price']

        summary_price -= self.get_coupon_discount()

        if self.__promotion:
            summary_price = summary_price - (summary_price * (self.__promotion['percentage'] / 100))

        return summary_price

    def toggle_product(self, product: Product, product_id: int | None = None) -> None:
        existing_index = None
        if product_id is not None:
            existing_index = next(
                (i for i, current_id in enumerate(self.__product_ids) if current_id == product_id),
                None
            )
        elif product in self.__products:
            existing_index = self.__products.index(product)

        if existing_index is not None:
            self.__products.pop(existing_index)
            self.__product_ids.pop(existing_index)
            return

        self.__products.append(product)
        self.__product_ids.append(product_id)

    def use_promotion(self, promotion: Promotion) -> None:
        if self.__promotion == promotion:
            self.__promotion = None
            return

        self.__promotion = promotion

    def use_coupon(self, coupon: Coupon) -> None:
        if self.__coupon == coupon:
            self.__coupon = None
            return

        self.__coupon = coupon