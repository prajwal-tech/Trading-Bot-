#!/usr/bin/env python3
"""
CLI entry point for the trading bot.
"""
import os
import sys
from typing import Optional

import click
from colorama import init, Fore, Style

from bot import (
    BinanceFuturesClient,
    BinanceClientError,
    OrderManager,
    ValidationError,
    setup_logging
)

# Initialize colorama for cross-platform colored output
init(autoreset=True)


def get_api_credentials() -> tuple:
    """
    Get API credentials from environment variables.
    
    Returns:
        Tuple of (api_key, api_secret)
    """
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print(f"{Fore.RED}Error: API credentials not found!")
        print(f"{Fore.YELLOW}Please set the following environment variables:")
        print("  - BINANCE_API_KEY")
        print("  - BINANCE_API_SECRET")
        print(f"\n{Fore.CYAN}You can set them in a .env file or export them:")
        print("  export BINANCE_API_KEY='your_api_key'")
        print("  export BINANCE_API_SECRET='your_api_secret'")
        sys.exit(1)
    
    return api_key, api_secret


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """
    Binance Futures Testnet Trading Bot
    
    A command-line tool for placing orders on Binance Futures Testnet.
    """
    pass


@cli.command()
@click.option('--symbol', '-s', required=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', '-d', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), 
              help='Order side')
@click.option('--type', '-t', 'order_type', required=True, 
              type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), 
              help='Order type')
@click.option('--quantity', '-q', required=True, help='Order quantity')
@click.option('--price', '-p', default=None, help='Order price (required for LIMIT orders)')
def order(symbol: str, side: str, order_type: str, quantity: str, price: Optional[str]):
    """
    Place an order on Binance Futures Testnet.
    
    Examples:
    
      # Place a market buy order
      python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
    
      # Place a limit sell order
      python cli.py order -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000
    """
    logger = setup_logging()
    
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}Binance Futures Trading Bot - Order Placement")
    print(f"{Fore.CYAN}{'=' * 60}\n")
    
    try:
        # Get API credentials
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        print(f"{Fore.YELLOW}Initializing Binance Futures client...")
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Test connectivity
        print(f"{Fore.YELLOW}Testing API connectivity...")
        if not client.test_connectivity():
            print(f"{Fore.RED}Failed to connect to Binance API")
            sys.exit(1)
        
        print(f"{Fore.GREEN}✓ Connected to Binance Futures Testnet\n")
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Display order request summary
        print(f"{Fore.CYAN}Order Request Summary:")
        print(f"{Fore.CYAN}{'-' * 60}")
        print(f"Symbol:       {symbol}")
        print(f"Side:         {side.upper()}")
        print(f"Type:         {order_type.upper()}")
        print(f"Quantity:     {quantity}")
        if price:
            print(f"Price:        {price}")
        print(f"{Fore.CYAN}{'-' * 60}\n")
        
        # Confirm order placement
        if not click.confirm(f"{Fore.YELLOW}Do you want to place this order?"):
            print(f"{Fore.YELLOW}Order cancelled by user")
            sys.exit(0)
        
        print(f"\n{Fore.YELLOW}Placing order...")
        
        # Place order
        response = order_manager.place_order(
            symbol=symbol,
            side=side.upper(),
            order_type=order_type.upper(),
            quantity=quantity,
            price=price
        )
        
        # Print success message with colored output
        print(f"\n{Fore.GREEN}{'=' * 60}")
        print(f"{Fore.GREEN}✓ ORDER PLACED SUCCESSFULLY")
        print(f"{Fore.GREEN}{'=' * 60}")
        
        # Print order details
        order_manager.print_order_summary(response)
        
        print(f"{Fore.CYAN}Check logs/ directory for detailed execution logs.\n")
        
    except ValidationError as e:
        print(f"\n{Fore.RED}Validation Error: {str(e)}\n")
        logger.error(f"Validation error: {str(e)}")
        sys.exit(1)
    
    except BinanceClientError as e:
        print(f"\n{Fore.RED}Binance API Error: {str(e)}\n")
        logger.error(f"Binance API error: {str(e)}")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n{Fore.RED}Unexpected Error: {str(e)}\n")
        logger.exception("Unexpected error occurred")
        sys.exit(1)


@cli.command()
def test():
    """
    Test API connectivity and display account information.
    """
    logger = setup_logging()
    
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}Testing Binance Futures API Connection")
    print(f"{Fore.CYAN}{'=' * 60}\n")
    
    try:
        # Get API credentials
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        print(f"{Fore.YELLOW}Initializing client...")
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Test connectivity
        print(f"{Fore.YELLOW}Testing connectivity...")
        if client.test_connectivity():
            print(f"{Fore.GREEN}✓ API connectivity successful\n")
        else:
            print(f"{Fore.RED}✗ API connectivity failed\n")
            sys.exit(1)
        
        # Get server time
        print(f"{Fore.YELLOW}Fetching server time...")
        server_time = client.get_server_time()
        print(f"{Fore.GREEN}✓ Server time: {server_time}\n")
        
        # Get account info
        print(f"{Fore.YELLOW}Fetching account information...")
        account_info = client.get_account_info()
        
        print(f"{Fore.GREEN}✓ Account Information:")
        print(f"{Fore.CYAN}{'-' * 60}")
        print(f"Can Trade:    {account_info.get('canTrade')}")
        print(f"Can Deposit:  {account_info.get('canDeposit')}")
        print(f"Can Withdraw: {account_info.get('canWithdraw')}")
        
        # Display balances
        assets = account_info.get('assets', [])
        print(f"\n{Fore.CYAN}Asset Balances:")
        for asset in assets:
            balance = float(asset.get('walletBalance', 0))
            if balance > 0:
                print(f"  {asset.get('asset')}: {balance}")
        
        print(f"{Fore.CYAN}{'-' * 60}\n")
        
        print(f"{Fore.GREEN}✓ All tests passed successfully!\n")
        
    except BinanceClientError as e:
        print(f"\n{Fore.RED}API Error: {str(e)}\n")
        logger.error(f"API error: {str(e)}")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n{Fore.RED}Error: {str(e)}\n")
        logger.exception("Error during testing")
        sys.exit(1)


@cli.command()
@click.option('--symbol', '-s', help='Filter by symbol (optional)')
def positions(symbol: Optional[str]):
    """
    Display current open positions.
    """
    logger = setup_logging()
    
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}Open Positions")
    print(f"{Fore.CYAN}{'=' * 60}\n")
    
    try:
        # Get API credentials
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Get account info
        print(f"{Fore.YELLOW}Fetching positions...")
        account_info = client.get_account_info()
        
        positions = account_info.get('positions', [])
        
        # Filter by symbol if provided
        if symbol:
            positions = [p for p in positions if p.get('symbol') == symbol.upper()]
        
        # Filter only positions with non-zero amount
        active_positions = [
            p for p in positions 
            if float(p.get('positionAmt', 0)) != 0
        ]
        
        if not active_positions:
            print(f"{Fore.YELLOW}No open positions found.\n")
            return
        
        print(f"{Fore.GREEN}Found {len(active_positions)} open position(s):\n")
        
        for pos in active_positions:
            print(f"{Fore.CYAN}{'-' * 60}")
            print(f"Symbol:           {pos.get('symbol')}")
            print(f"Position Amount:  {pos.get('positionAmt')}")
            print(f"Entry Price:      {pos.get('entryPrice')}")
            print(f"Unrealized PNL:   {pos.get('unrealizedProfit')}")
            print(f"Leverage:         {pos.get('leverage')}")
        
        print(f"{Fore.CYAN}{'-' * 60}\n")
        
    except BinanceClientError as e:
        print(f"\n{Fore.RED}API Error: {str(e)}\n")
        logger.error(f"API error: {str(e)}")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n{Fore.RED}Error: {str(e)}\n")
        logger.exception("Error fetching positions")
        sys.exit(1)


@cli.command()
@click.option('--symbol', '-s', help='Filter by symbol (optional)')
def orders(symbol: Optional[str]):
    """
    Display current open orders.
    """
    logger = setup_logging()
    
    print(f"\n{Fore.CYAN}{'=' * 60}")
    print(f"{Fore.CYAN}Open Orders")
    print(f"{Fore.CYAN}{'=' * 60}\n")
    
    try:
        # Get API credentials
        api_key, api_secret = get_api_credentials()
        
        # Initialize client
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Get open orders
        print(f"{Fore.YELLOW}Fetching open orders...")
        open_orders = client.get_open_orders(symbol=symbol.upper() if symbol else None)
        
        if not open_orders:
            print(f"{Fore.YELLOW}No open orders found.\n")
            return
        
        print(f"{Fore.GREEN}Found {len(open_orders)} open order(s):\n")
        
        for order in open_orders:
            print(f"{Fore.CYAN}{'-' * 60}")
            print(f"Order ID:      {order.get('orderId')}")
            print(f"Symbol:        {order.get('symbol')}")
            print(f"Side:          {order.get('side')}")
            print(f"Type:          {order.get('type')}")
            print(f"Price:         {order.get('price')}")
            print(f"Quantity:      {order.get('origQty')}")
            print(f"Status:        {order.get('status')}")
        
        print(f"{Fore.CYAN}{'-' * 60}\n")
        
    except BinanceClientError as e:
        print(f"\n{Fore.RED}API Error: {str(e)}\n")
        logger.error(f"API error: {str(e)}")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n{Fore.RED}Error: {str(e)}\n")
        logger.exception("Error fetching orders")
        sys.exit(1)


if __name__ == '__main__':
    cli()
