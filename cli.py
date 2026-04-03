import argparse
import sys
from bot.validators import validate_order_inputs
from bot.orders import place_market_order, place_limit_order
from bot.exceptions import TradingBotException
from bot.logging_config import logger

def print_summary(symbol, side, order_type, quantity, price):
    print("\n--- Order Summary ---")
    print(f"Symbol:   {symbol}")
    print(f"Side:     {side}")
    print(f"Type:     {order_type}")
    print(f"Quantity: {quantity}")
    if price is None:
        print(f"Price:    (none)")
    else:
        print(f"Price:    {price}")
    print("---------------------\n")

def print_response(response):
    print("--- Response ---")
    print(f"Order ID:          {response.get('orderId')}")
    print(f"Status:            {response.get('status')}")
    print(f"Executed Quantity: {response.get('executedQty')}")
    avg_price = response.get('avgPrice')
    if avg_price:
        print(f"Average Price:     {avg_price}")
    print("----------------\n")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet CLI Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, help="Order side: BUY or SELL")
    parser.add_argument("--order_type", type=str, required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=float, required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Validate Inputs
        validated_data = validate_order_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        symbol = validated_data["symbol"]
        side = validated_data["side"]
        order_type = validated_data["order_type"]
        quantity = validated_data["quantity"]
        price = validated_data["price"]

        print_summary(symbol, side, order_type, quantity, price)

        # Place Order
        if order_type == "MARKET":
            response = place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(symbol, side, quantity, price)
        else:
            raise TradingBotException(f"Unsupported order type: {order_type}")

        print_response(response)
        print("Final message: SUCCESS")
        logger.info("Order executed successfully from CLI.")

    except TradingBotException as e:
        logger.error(f"TradingBotException: {str(e)}")
        print(f"Final message: FAILURE\nError details: {str(e)}")
        sys.exit(1)
    except ValueError as e:
        logger.error(f"ValueError: {str(e)}")
        print(f"Final message: FAILURE\nError details: {str(e)}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unhandled Exception: {str(e)}")
        print(f"Final message: FAILURE\nUnexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
