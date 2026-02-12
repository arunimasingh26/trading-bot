from .exceptions import ValidationError


ALLOWED_SIDES = {"BUY", "SELL"}
ALLOWED_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}

def validate_symbol(symbol: str) -> str:
    if not symbol:
        raise ValidationError("Symbol is required.")

    symbol = symbol.upper()

    if not symbol.isalnum():
        raise ValidationError("Symbol must be alphanumeric (e.g., BTCUSDT).")

    return symbol


def validate_side(side: str) -> str:
    if not side:
        raise ValidationError("Side is required.")

    side = side.upper()

    if side not in ALLOWED_SIDES:
        raise ValidationError(f"Side must be one of {ALLOWED_SIDES}.")

    return side


def validate_order_type(order_type: str) -> str:
    if not order_type:
        raise ValidationError("Order type is required.")

    order_type = order_type.upper()

    if order_type not in ALLOWED_ORDER_TYPES:
        raise ValidationError(f"Order type must be one of {ALLOWED_ORDER_TYPES}.")

    return order_type


def validate_quantity(quantity: float) -> float:
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError("Quantity must be a number.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")

    return quantity

def validate_price(price, order_type: str, stop_price=None):
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        price = float(price)
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
        return price
    elif order_type == "STOP_LIMIT":
        if price is None or stop_price is None:
            raise ValidationError("Both price and stop price are required for STOP-LIMIT orders.")
        price = float(price)
        stop_price = float(stop_price)
        if price <= 0 or stop_price <= 0:
            raise ValidationError("Price and stop price must be greater than 0.")
        return price, stop_price
    return None
