import logging
from bot.client import BinanceFuturesClient


class OrderManager:
    def __init__(self):
        self.client = BinanceFuturesClient().get_client()

    def place_market_order(self, symbol, side, quantity):
        try:
            logging.info(
                f"MARKET Order Request -> Symbol: {symbol}, Side: {side}, Quantity: {quantity}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logging.info(f"MARKET Order Response -> {order}")

            return order

        except Exception as e:
            logging.error(f"MARKET Order Error -> {str(e)}")
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logging.info(
                f"LIMIT Order Request -> Symbol: {symbol}, Side: {side}, Quantity: {quantity}, Price: {price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logging.info(f"LIMIT Order Response -> {order}")

            return order

        except Exception as e:
            logging.error(f"LIMIT Order Error -> {str(e)}")
            raise