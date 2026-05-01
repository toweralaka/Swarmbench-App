from app.config import TAX_STRUCTURE

def apply_tax(price):
    for tupl in TAX_STRUCTURE:
        if price <= float(tupl[0]):
            tax = tupl[1]
    return price + (price * tax)
