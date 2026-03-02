def calculate_discount(price):
    if price > 1000:
        return price * 0.85
    elif price > 500:
        return price * 0.9
    else:
        return price