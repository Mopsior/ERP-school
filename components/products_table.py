from classes.product import Product
from classes.table_column import Column
from classes.table_row import Row
from components.render_table import render_table


def products_table(
        data: list[Product],
        starting_row: int,
        selected: list[Product] | None = None,
        promotion: float | None = None,
        coupon: float | None = None,
        summary: str | None = None
):
    columns: list[Column] = [
        Column(
            header="CENA",
            key="price",
            width=9,
            decorator=" zł"
        )
    ]

    addon_rows: list[Row] = []

    if promotion:
        addon_rows.append(
            Row("PROMOCJE", promotion, decorator=" %", numbers_with_precision=False)
        )

    if coupon is not None:
        addon_rows.append(
            Row("KUPON", coupon, decorator=" %", numbers_with_precision=False)
        )

    if summary:
        addon_rows.append(
            Row("SUMA", summary)
        )

    render_table(
        data=data,
        starting_row=starting_row,
        left_header="NAZWA",
        left_key="name",
        columns=columns,
        selected=selected,
        addon_rows=addon_rows
    )