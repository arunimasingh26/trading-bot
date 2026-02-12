import argparse
import logging
import sys

from bot.config import Settings
from bot.logging_config import setup_logging
from bot.orders import place_order
from bot.exceptions import (
    ValidationError,
    ExchangeAPIError,
    ConfigurationError,
)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Simplified Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side (BUY/SELL)")
    parser.add_argument("--type", required=True, help="Order type (MARKET/LIMIT/STOP_LIMIT)")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT and STOP-LIMIT orders)")
    parser.add_argument("--stop_price", required=False, help="Stop price (required for STOP-LIMIT orders)")

    return parser.parse_args()


def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    try:
        # Validate configuration
        Settings.validate()

        args = parse_arguments()

        logger.info("Starting order placement process.")

        result = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,  # new argument for STOP-LIMIT
        )

        # Print clean user output
        print("\nOrder Request Summary")
        print("----------------------")
        print(f"Symbol: {result['symbol']}")
        print(f"Side: {result['side']}")
        print(f"Type: {result['type']}")
        print(f"Order ID: {result['orderId']}")
        print(f"Status: {result['status']}")
        print(f"Executed Quantity: {result['executedQty']}")
        print(f"Average Price: {result['avgPrice']}")
        print("\nOrder placed successfully!")

    except ValidationError as e:
        print(f"Validation Error: {e}")
        sys.exit(1)

    except ExchangeAPIError as e:
        print(f"API Error: {e}")
        sys.exit(1)

    except ConfigurationError as e:
        print(f"Configuration Error: {e}")
        sys.exit(1)

    except Exception as e:
        logger.exception("Unexpected error occurred.")
        print("An unexpected error occurred. Check logs for details.")
        sys.exit(1)


if __name__ == "__main__":
    main()
