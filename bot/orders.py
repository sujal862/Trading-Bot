from bot.client import binance_client
from bot.logging_config import logger

def place_market_order(symbol: str, side: str, quantity: float):
    logger.info(f"Preparing MARKET order for {symbol} | Side: {side} | Qty: {quantity}")
    
    kwargs = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity
    }
    
    client = binance_client.get_client()
    return binance_client.handle_api_call(client.futures_create_order, **kwargs)

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    logger.info(f"Preparing LIMIT order for {symbol} | Side: {side} | Qty: {quantity} | Price: {price}")
    
    kwargs = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC" # Good Till Canceled
    }
    
    client = binance_client.get_client()
    return binance_client.handle_api_call(client.futures_create_order, **kwargs)
