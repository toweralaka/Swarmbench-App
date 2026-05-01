from app.pricing import apply_discount
from app.tax import apply_tax

def calculate_total(price, quantity, is_taxable):
    discounted = apply_discount(price, quantity)
    return price + apply_tax(apply_discount(discounted))
