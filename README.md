# Simplified Binance Futures Trading Bot (Testnet)

## Project Overview

This Python application allows users to place **MARKET, LIMIT, and STOP-LIMIT orders** on the **Binance Futures Testnet (USDT-M)**. The bot features a **CLI interface**, input validation, structured logging, and proper error handling. It is modular, reusable, and designed for experimentation and testing with Binance’s Testnet API.

---

## Features

* Place **MARKET** and **LIMIT** orders on Binance Futures Testnet.
* Place **STOP-LIMIT** orders (bonus feature).
* Command-line interface with validated input (`symbol`, `side`, `order_type`, `quantity`, `price`, `stop_price`).
* Structured logging of all API requests, responses, and errors.
* Modular Python structure for maintainability and reusability.

---

## Project Structure

```
trading_bot/
│   .env
│   .env.example
│   .gitignore
│   cli.py
│   README.md
│   requirements.txt
│
├───bot
│   │   client.py        # Binance client wrapper
│   │   config.py        # API keys & configuration
│   │   exceptions.py    # Custom exceptions
│   │   logging_config.py
│   │   orders.py        # Order placement logic
│   │   validators.py    # Input validation
│   │   __init__.py
│
└───logs
        trading.log       # Order & API request logs
```

---

## Setup / Installation

1. **Clone the repository**:

```bash
git clone https://github.com/arunimasingh26/trading-bot.git
cd trading_bot
```

2. **Create a virtual environment**:

```bash
python -m venv venv
```

3. **Activate the virtual environment**:

* **Windows**:

```bash
venv\Scripts\activate
```

* **Linux / MacOS**:

```bash
source venv/bin/activate
```

4. **Install dependencies**:

```bash
pip install -r requirements.txt
```

5. **Create a `.env` file** (or copy `.env.example`) with your Binance Testnet credentials:

```env
BINANCE_API_KEY=<your_testnet_api_key>
BINANCE_API_SECRET=<your_testnet_api_secret>
BASE_URL=https://testnet.binancefuture.com
```

6. **Ensure the `logs/` directory exists** for logging.

---

## Usage / How to Run

The bot is run via the CLI (`cli.py`).

### Arguments

| Argument       | Description                                     | Required |
| -------------- | ----------------------------------------------- | -------- |
| `--symbol`     | Trading symbol (e.g., BTCUSDT)                  | Yes      |
| `--side`       | Order side (`BUY` or `SELL`)                    | Yes      |
| `--type`       | Order type (`MARKET`, `LIMIT`, `STOP_LIMIT`)    | Yes      |
| `--quantity`   | Order quantity                                  | Yes      |
| `--price`      | Limit price (required for LIMIT and STOP_LIMIT) | No       |
| `--stop_price` | Stop price (required for STOP_LIMIT)            | No       |

---

### Examples

1. **MARKET Order (Buy 0.01 BTC)**

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

2. **LIMIT Order (Sell 0.01 BTC at 63,000 USDT)**

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 63000
```

3. **STOP-LIMIT Order (Sell 0.01 BTC, trigger at 59,800, limit at 59,500)**

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.01 --price 59500 --stop_price 59800
```

---

## Assumptions

* Users have a **Testnet USDT balance**.
* **LIMIT and STOP-LIMIT prices** must follow Testnet rules (cannot be below/above allowed thresholds).
* Only **one symbol per CLI call** is supported.
* Orders are executed on **Testnet**, not live Binance.