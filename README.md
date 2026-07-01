Binance Futures Testnet Trading Bot

Overview:

This project is a Python-based trading bot that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders through a command-line interface (CLI) with proper validation, logging, and exception handling.

Features:

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL orders
- Command-line interface using argparse
- Input validation
- Logging of API requests, responses, and errors
- Exception handling
- Secure API key management using a .env file

Project Structure:


trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── cli.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
├── .env
├── .gitignore
├── main.py
├── README.md
└── requirements.txt


Installation:

1. Clone the repository.

2. Create a virtual environment.


python -m venv venv


3. Activate the virtual environment.

Windows:


venv\Scripts\activate


4. Install dependencies.

pip install -r requirements.txt

5. Create a `.env` file.

BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
BASE_URL=https://testnet.binancefuture.com

Running the Bot

MARKET Order

python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT Order

python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000

Assumptions:

- Binance Futures Testnet account is created.
- API credentials are generated from the Testnet.
- The Futures wallet contains sufficient test USDT balance.

Technologies Used:

- Python 3
- python-binance
- python-dotenv
