
def apply_discount(price, code):
    if code.upper() == "F5":
        return price * 0.9

    return price
