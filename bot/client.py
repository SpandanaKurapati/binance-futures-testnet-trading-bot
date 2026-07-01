import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")


class BinanceFuturesClient:
    def __init__(self):
        self.client = Client(
            api_key=API_KEY,
            api_secret=API_SECRET,
            testnet=True
        )

    def get_client(self):
        return self.client