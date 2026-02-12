import logging
from typing import Any, Dict

from .client import BinanceFuturesClient
from .validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from .exceptions import ValidationError, ExchangeAPIError

logger = logging.getLogger(__name__)


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity,
    price=None,
    stop_price=None,  
) -> Dict[str, Any]:
    """
    High-level order placement logic.
    Validates input, sends order to client, and formats response.
    """

    # Validate inputs
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)

    if order_type == "STOP_LIMIT":
        price, stop_price = validate_price(price, order_type, stop_price)
    else:
        price = validate_price(price, order_type)

    logger.info(
        f"Validated inputs | symbol={symbol}, side={side}, "
        f"type={order_type}, quantity={quantity}, price={price}, stop_price={stop_price}"
    )

    # Initialize client
    client = BinanceFuturesClient()

    # Send order
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
        stop_price=stop_price,  # pass stop_price to client
    )

    # Extract relevant details
    # Extract relevant details
    if "algoId" in response:
        # STOP-LIMIT / conditional order
        order_summary = {
            "symbol": response.get("symbol"),
            "orderId": response.get("algoId"),
            "status": response.get("algoStatus"),
            "side": response.get("side"),
            "type": response.get("orderType"),
            "executedQty": response.get("quantity"),
            "avgPrice": response.get("price"),
        }
    else:
        order_summary = {
            "symbol": response.get("symbol"),
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "side": response.get("side"),
            "type": response.get("type"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice"),
        }


    logger.info(f"Formatted order summary: {order_summary}")

    return order_summary
