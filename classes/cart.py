from classes.product import Product
from classes.promotion import Promotion


class Cart:
    __products: list[Product] = []
    __promotion: Promotion | None = None

    def get_products(self) -> list[Product]:
        return self.__products

    def get_promotion(self) -> Promotion | None:
        return self.__promotion

    def get_summary_price(self) -> float | None:
        if not self.__products: return None
        summary_price: float = 0

        for product in self.__products:
            summary_price += product['price']

        if self.__promotion:
            summary_price = summary_price - (summary_price * (self.__promotion['percentage'] / 100))

        return summary_price

    def toggle_product(self, product: Product) -> None:
        if product in self.__products:
            self.__products.remove(product)
            return

        self.__products.append(product)
        return

    def use_promotion(self, promotion: Promotion) -> None:
        if self.__promotion is promotion:
            self.__promotion = None
            return

        self.__promotion = promotion