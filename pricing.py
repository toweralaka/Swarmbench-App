from app.config import DISCOUNT_RATE

def apply_discount(price, quantity):
    discount = DISCOUNT_RATE[str(quantity)]
    return price - (price * discount)
