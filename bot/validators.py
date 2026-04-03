from enum import Enum
from typing import Optional
from bot.exceptions import ValidationError

class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"

def validate_order_inputs(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None):
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string.")
    
    if side.upper() not in [s.value for s in OrderSide]:
        raise ValidationError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
        
    if order_type.upper() not in [t.value for t in OrderType]:
        raise ValidationError(f"Invalid order type: {order_type}. Must be 'MARKET' or 'LIMIT'.")
        
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")
        
    if order_type.upper() == OrderType.LIMIT.value and (price is None or price <= 0):
        raise ValidationError("Price is required and must be greater than 0 for LIMIT orders.")

    return {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "order_type": order_type.upper(),
        "quantity": quantity,
        "price": price
    }
