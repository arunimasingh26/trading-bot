import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from .config import Settings
from .exceptions import ExchangeAPIError


logger = logging.getLogger(__name__)


class BinanceFuturesClient:
    """
    Wrapper around Binance Futures Testnet API.
    Handles order placement and API error management.
    """

    def __init__(self):
        Settings.validate()

        self.client = Client(
            api_key=Settings.BINANCE_API_KEY,
            api_secret=Settings.BINANCE_SECRET_KEY,
            testnet=True
        )

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
        stop_price: float | None = None,  # new optional argument
    ) -> dict:
        """
        Place a MARKET, LIMIT, or STOP-LIMIT order on Binance Futures Testnet.
        """

        try:
            logger.info(
                f"Placing order | symbol={symbol} side={side} "
                f"type={order_type} quantity={quantity} price={price} stop_price={stop_price}"
            )

            if order_type == "MARKET":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                )

            elif order_type == "LIMIT":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC",
                )

            elif order_type == "STOP_LIMIT":
                # STOP-LIMIT order requires both stopPrice and price
                if stop_price is None or price is None:
                    raise ExchangeAPIError("STOP-LIMIT order requires both stop_price and price.")

                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="STOP",  # Binance Futures API uses STOP for stop-limit orders
                    quantity=quantity,
                    price=price,
                    stopPrice=stop_price,
                    timeInForce="GTC",
                )

            else:
                raise ExchangeAPIError(f"Unsupported order type: {order_type}")

            logger.info(f"Order response: {response}")

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e.message}")
            raise ExchangeAPIError(f"Binance API error: {e.message}") from e

        except BinanceRequestException as e:
            logger.error(f"Network error: {str(e)}")
            raise ExchangeAPIError("Network error while communicating with Binance.") from e

        except Exception as e:
            logger.exception("Unexpected error while placing order.")
            raise ExchangeAPIError("Unexpected error occurred.") from e
