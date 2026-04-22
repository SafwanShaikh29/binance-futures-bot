import argparse
import os
import sys

# Import our custom modules
from bot.logging_config import setup_logger
from bot.validators import validate_order_input
from bot.client import get_binance_client
from bot.orders import place_futures_order

# Import Binance exceptions for clean CLI error handling
from binance.exceptions import BinanceAPIException, BinanceRequestException

def main():
    # 1. Parse Arguments
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('--symbol', type=str, required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument('--side', type=str, choices=['BUY', 'SELL'], required=True, help="Order side")
    parser.add_argument('--type', type=str, choices=['MARKET', 'LIMIT'], required=True, help="Order type")
    parser.add_argument('--quantity', type=float, required=True, help="Amount to trade")
    parser.add_argument('--price', type=float, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    # 2. Input Validation
    try:
        validate_order_input(args.type, args.quantity, args.price)
    except ValueError as e:
        parser.error(f"Validation Error: {e}")

    # 3. Output Request Summary
    print("\n" + "="*30)
    print(" 📝 ORDER REQUEST SUMMARY")
    print("="*30)
    print(f" Symbol:   {args.symbol.upper()}")
    print(f" Side:     {args.side}")
    print(f" Type:     {args.type}")
    print(f" Quantity: {args.quantity}")
    if args.type == 'LIMIT':
        print(f" Price:    {args.price}")
    print("="*30 + "\n")

    # 4. Auth Check
    api_key = os.environ.get('BINANCE_TESTNET_API_KEY')
    api_secret = os.environ.get('BINANCE_TESTNET_API_SECRET')

    if not api_key or not api_secret:
        print("❌ ERROR: Missing API Credentials.")
        print("Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET as environment variables.")
        sys.exit(1)

    # 5. Execution & Error Handling
    logger = setup_logger()
    
    try:
        # Initialize Client
        client = get_binance_client(api_key, api_secret, logger)
        
        # Place Order
        response = place_futures_order(
            client=client,
            logger=logger,
            symbol=args.symbol.upper(),
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # 6. Output Response Details
        print("✅ SUCCESS: Order Successfully Placed!")
        print("\n" + "-"*30)
        print(" 📊 ORDER RESPONSE DETAILS")
        print("-"*30)
        print(f" Order ID:     {response.get('orderId')}")
        print(f" Status:       {response.get('status')}")
        print(f" Executed Qty: {response.get('executedQty')}")
        print(f" Avg Price:    {response.get('avgPrice', 'N/A')}")
        print("-"*30 + "\n")
        print("Check 'bot.log' for full API request/response logs.")

    except BinanceAPIException as bae:
        print(f"❌ EXCHANGE API ERROR: {bae.message} (Code: {bae.status_code})")
    except BinanceRequestException:
        print("❌ NETWORK ERROR: Failed to connect to Binance API. Check your internet connection.")
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {e}")

if __name__ == "__main__":
    main()