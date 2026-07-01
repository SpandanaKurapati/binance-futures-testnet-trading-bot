import argparse

from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Validate user input
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(order_type, args.price)

        manager = OrderManager()

        # Print Order Request
        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")

        if order_type == "LIMIT":
            print(f"Price      : {price}")

        # Place Order
        if order_type == "MARKET":
            response = manager.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )
        else:
            response = manager.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )

        # Print FULL response for debugging
        print("\n========== FULL ORDER RESPONSE ==========")
        print(response)

        print("\n✅ Order placed successfully!")

    except Exception as e:
        print("\n❌ Order Failed!")
        print(f"Reason: {e}")