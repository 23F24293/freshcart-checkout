from decimal import Decimal, ROUND_HALF_UP

VAT_RATE = Decimal("0.05")
FREE_DELIVERY_FROM = Decimal("20.000")
DELIVERY_FEE = Decimal("1.500")
BAISA = Decimal("0.001")


def money(value: Decimal) -> Decimal:
    return value.quantize(BAISA, rounding=ROUND_HALF_UP)


def checkout(cart: list[dict], stock: dict[str, int], tier: str) -> dict:
    subtotal = Decimal("0")
    for item in cart:
        if item["qty"] > stock.get(item["id"], 0):
            return {"status": "REJECTED", "reason": "OUT_OF_STOCK"}
        subtotal += Decimal(str(item["price"])) * item["qty"]

    if subtotal == 0:
        return {"status": "REJECTED", "reason": "EMPTY_CART"}

    if tier == "GOLD":
        rate = Decimal("0.10")
    elif tier == "SILVER":
        rate = Decimal("0.05")
    else:
        rate = Decimal("0")

    discount = money(subtotal * rate)
    discounted = subtotal - discount
    if discounted >= FREE_DELIVERY_FROM:
        delivery = Decimal("0")
    else:
        delivery = DELIVERY_FEE

    vat = money(discounted * VAT_RATE)
    total = money(discounted + vat + delivery)
    return {
        "status": "APPROVED",
        "subtotal": money(subtotal),
        "discount": discount,
        "delivery": money(delivery),
        "vat": vat,
        "total": total,
    }
