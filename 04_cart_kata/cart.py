
def calculate_total(items, discount_code=None, include_shipping=False):
    total = 0

    for item in items:
        quantity = item["quantity"]

        if quantity < 0:
            raise ValueError("La cantidad no puede ser negativa")

        total += item["price"] * quantity

    if discount_code == "F5":
        total *= 0.90

    if include_shipping and 0 < total < 50:
        total += 4.99

    return round(total, 2)
