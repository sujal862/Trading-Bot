# Binance Futures Testnet Trading Bot (CLI)

A clean, production-quality Python CLI application for placing orders on the Binance Futures Testnet (USDT-M).

## Features
- Place `MARKET` and `LIMIT` orders.
- Supports `BUY` and `SELL` sides.
- Input validation to prevent obvious errors (e.g., missing price on limit orders).
- Robust logging mapping to `logs/app.log`.
- Graceful error handling (validation errors, network exceptions, API rejections).

---

## 1. Setup Instructions

### Prerequisites
- Python 3.8+
- [Git](https://git-scm.com/)

### Installation
1. Clone the repository and navigate to the project directory:
   ```bash
   cd trading_bot
   ```
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure your environment variables by copying the template:
   ```bash
   # On macOS/Linux:
   cp .env.example .env
   # On Windows:
   copy .env.example .env
   ```

---

## 2. How to Get API Keys

To trade on the Testnet, you need dedicated Testnet API keys (your regular Binance API keys won't work).

1. Go to the [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures/BTCUSDT).
2. Log in with your Binance account (or create a Testnet account if prompted - you can sign in with your regular binance credentials, Google, or GitHub).
3. Scroll down to the bottom of the trading interface until you find the **API Key** section.
4. Click **Generate API Key**.
5. Copy the **API Key** and **API Secret**.
6. Paste them into your `.env` file:
   ```ini
   BINANCE_API_KEY=your_copied_api_key
   BINANCE_API_SECRET=your_copied_api_secret
   ```

---

## 3. How to Run

Use the `cli.py` script to place orders. 

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.01
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.01 --price 65000
```

### CLI Arguments
- `--symbol` (required): Trading pair (e.g., `BTCUSDT`, `ETHUSDT`)
- `--side` (required): `BUY` or `SELL`
- `--order_type` (required): `MARKET` or `LIMIT`
- `--quantity` (required): Float amount of the asset to trade
- `--price` (optional): Float price, **required** if `--order_type` is `LIMIT`

---

## 4. Example Output

**Success:**
```text
--- Order Summary ---
Symbol:   BTCUSDT
Side:     BUY
Type:     MARKET
Quantity: 0.01
Price:    (none)
---------------------

--- Response ---
Order ID:          3456789123
Status:            NEW
Executed Quantity: 0.0
Average Price:     0.00000
----------------

Final message: SUCCESS
```

**Failure:**
```text
--- Order Summary ---
Symbol:   BTCUSDT
Side:     SELL
Type:     LIMIT
Quantity: 0.01
Price:    -500.0
---------------------

Final message: FAILURE
Error details: Price is required and must be greater than 0 for LIMIT orders.
```

All requests, responses, and errors are securely logged in `logs/app.log`.

---

## 5. Assumptions

- You are trading **USDT-M** Futures contracts.
- You have a sufficient testnet balance (the testnet usually provides initial simulated funds, but you can add more via the testnet faucet widget if needed).
- "Good Till Canceled" (GTC) is used as the default Time-in-Force for `LIMIT` orders.
- The user operates in an environment allowing HTTPS communication with `testnet.binancefuture.com` without special corporate proxy configurations.
