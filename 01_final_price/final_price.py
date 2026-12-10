def calculate_final_price(price, discount_code):
    VAT = 0.21

    if discount_code == "WELCOME":
        price = price - 10

    price = price * (1 + VAT)

    return round(price, 2)