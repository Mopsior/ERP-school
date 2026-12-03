class Row:
    def __init__(
            self,
            header: str,
            value: str | int | float,
            decorator: str | None = None,
            numbers_with_precision: bool = True
    ):
        self.header = header
        self.value = value
        self.decorator = decorator
        self.numbers_with_precision = numbers_with_precision
