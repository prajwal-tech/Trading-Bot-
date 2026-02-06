#!/usr/bin/env python3
"""
Example test script demonstrating bot usage.
Run this after setting up your API credentials.
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from bot import BinanceFuturesClient, OrderManager, BinanceClientError


def main():
    """Run example tests."""
    
    print("=" * 70)
    print("BINANCE FUTURES TRADING BOT - EXAMPLE TEST SCRIPT")
    print("=" * 70)
    print()
    
    # Get credentials
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print("ERROR: Please set BINANCE_API_KEY and BINANCE_API_SECRET")
        print("You can copy .env.example to .env and add your credentials")
        sys.exit(1)
    
    try:
        # Initialize client
        print("1. Initializing Binance Futures Client...")
        client = BinanceFuturesClient(api_key, api_secret)
        print("   ✓ Client initialized\n")
        
        # Test connectivity
        print("2. Testing API connectivity...")
        if client.test_connectivity():
            print("   ✓ Connection successful\n")
        else:
            print("   ✗ Connection failed\n")
            sys.exit(1)
        
        # Get account info
        print("3. Fetching account information...")
        account = client.get_account_info()
        print(f"   ✓ Can Trade: {account.get('canTrade')}")
        print(f"   ✓ Account loaded\n")
        
        # Get current BTC price
        print("4. Fetching current BTCUSDT price...")
        btc_price = client.get_symbol_price('BTCUSDT')
        print(f"   ✓ Current BTC price: ${btc_price:,.2f}\n")
        
        # Initialize order manager
        print("5. Initializing Order Manager...")
        order_manager = OrderManager(client)
        print("   ✓ Order manager ready\n")
        
        print("=" * 70)
        print("SETUP COMPLETE - YOU CAN NOW PLACE ORDERS")
        print("=" * 70)
        print()
        print("Example commands to try:")
        print()
        print("  # Place a market order")
        print("  python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001")
        print()
        print("  # Place a limit order")
        print("  python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 50000")
        print()
        print("  # View positions")
        print("  python cli.py positions")
        print()
        print("  # View open orders")
        print("  python cli.py orders")
        print()
        
    except BinanceClientError as e:
        print(f"\n✗ API Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
