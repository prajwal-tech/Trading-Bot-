# Binance Futures Trading Bot - Testnet

A professional Python trading bot for placing orders on Binance Futures Testnet (USDT-M). Built with clean architecture, comprehensive error handling, and detailed logging.

## Features

✅ **Order Types Supported:**
- Market Orders (BUY/SELL)
- Limit Orders (BUY/SELL)

✅ **Professional Features:**
- Clean, modular architecture (separate client, orders, and validation layers)
- Comprehensive input validation
- Detailed logging to file (all API requests/responses)
- Colored CLI output for better UX
- Proper error handling (API errors, network failures, validation errors)
- Type hints throughout the codebase

✅ **CLI Commands:**
- `order` - Place market or limit orders
- `test` - Test API connectivity and view account info
- `positions` - View current open positions
- `orders` - View current open orders

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance Futures API client wrapper
│   ├── orders.py            # Order placement and management logic
│   ├── validators.py        # Input validation utilities
│   └── logging_config.py    # Logging configuration
├── cli.py                   # CLI entry point (Click-based)
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment variables
└── README.md               # This file
```

## Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account
- API Key and Secret from Binance Futures Testnet

## Setup Instructions

### 1. Register for Binance Futures Testnet

1. Go to [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Register for an account
3. Generate API credentials:
   - Log in to the testnet
   - Go to API Management
   - Create a new API key
   - Save your API Key and Secret Key

### 2. Clone/Download the Project

```bash
# If using git
git clone <your-repo-url>
cd trading_bot

# Or extract from zip
unzip trading_bot.zip
cd trading_bot
```

### 3. Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 4. Configure API Credentials

Create a `.env` file in the project root:

```bash
# Create .env file
cat > .env << EOF
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
EOF
```

Or export as environment variables:

```bash
export BINANCE_API_KEY='your_api_key_here'
export BINANCE_API_SECRET='your_api_secret_here'
```

### 5. Test the Installation

```bash
python cli.py test
```

This will verify your API credentials and connection to Binance Futures Testnet.

## Usage Examples

### Basic Command Structure

```bash
python cli.py [COMMAND] [OPTIONS]
```

### 1. Test API Connection

```bash
python cli.py test
```

**Output:**
- API connectivity status
- Server time
- Account information
- Asset balances

### 2. Place a Market Order

**Buy Order:**
```bash
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
```

**Sell Order:**
```bash
python cli.py order -s ETHUSDT -d SELL -t MARKET -q 0.01
```

**Command Options:**
- `-s, --symbol`: Trading pair (e.g., BTCUSDT, ETHUSDT)
- `-d, --side`: BUY or SELL
- `-t, --type`: MARKET or LIMIT
- `-q, --quantity`: Order quantity
- `-p, --price`: Order price (required for LIMIT orders)

### 3. Place a Limit Order

**Buy Limit:**
```bash
python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 50000
```

**Sell Limit:**
```bash
python cli.py order -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2500
```

### 4. View Open Positions

**All positions:**
```bash
python cli.py positions
```

**Filter by symbol:**
```bash
python cli.py positions -s BTCUSDT
```

### 5. View Open Orders

**All orders:**
```bash
python cli.py orders
```

**Filter by symbol:**
```bash
python cli.py orders -s BTCUSDT
```

### 6. Get Help

```bash
# General help
python cli.py --help

# Command-specific help
python cli.py order --help
python cli.py test --help
```

## Sample Output

### Market Order Success

```
============================================================
Binance Futures Trading Bot - Order Placement
============================================================

Initializing Binance Futures client...
Testing API connectivity...
✓ Connected to Binance Futures Testnet

Order Request Summary:
------------------------------------------------------------
Symbol:       BTCUSDT
Side:         BUY
Type:         MARKET
Quantity:     0.001
------------------------------------------------------------

Do you want to place this order? [y/N]: y

Placing order...

============================================================
✓ ORDER PLACED SUCCESSFULLY
============================================================

============================================================
ORDER SUMMARY
============================================================
Order ID:         12345678
Symbol:           BTCUSDT
Side:             BUY
Type:             MARKET
Status:           FILLED
Quantity:         0.001
Executed Qty:     0.001
Average Price:    50123.45
============================================================
✓ Order placed successfully!

Check logs/ directory for detailed execution logs.
```

### Limit Order Success

```
============================================================
ORDER SUMMARY
============================================================
Order ID:         87654321
Symbol:           ETHUSDT
Side:             SELL
Type:             LIMIT
Status:           NEW
Quantity:         0.01
Executed Qty:     0.000
Price:            2500.00
============================================================
✓ Order placed successfully!
```

## Logging

All operations are logged to the `logs/` directory with timestamps:

**Log file naming:**
```
logs/trading_bot_YYYYMMDD_HHMMSS.log
```

**Log contents include:**
- API requests (method, endpoint, parameters)
- API responses (full response body)
- Order details (symbol, side, type, quantity, price)
- Errors and exceptions with stack traces
- Validation errors

**Example log entry:**
```
2025-02-06 10:30:15 - trading_bot - INFO - Logging initialized. Log file: logs/trading_bot_20250206_103015.log
2025-02-06 10:30:15 - trading_bot - INFO - Testing API connectivity...
2025-02-06 10:30:15 - trading_bot - DEBUG - Sending GET request to /fapi/v1/ping
2025-02-06 10:30:15 - trading_bot - DEBUG - Response status: 200
2025-02-06 10:30:15 - trading_bot - INFO - API connectivity test successful
2025-02-06 10:30:20 - trading_bot - INFO - ============================================================
2025-02-06 10:30:20 - trading_bot - INFO - PLACING MARKET ORDER
2025-02-06 10:30:20 - trading_bot - INFO - ============================================================
2025-02-06 10:30:20 - trading_bot - INFO - Symbol: BTCUSDT
2025-02-06 10:30:20 - trading_bot - INFO - Side: BUY
2025-02-06 10:30:20 - trading_bot - INFO - Quantity: 0.001
```

## Error Handling

The bot handles various error scenarios:

### 1. Validation Errors
```bash
# Missing required parameter
python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.001
# Error: Price is required for LIMIT orders

# Invalid symbol format
python cli.py order -s BTC -d BUY -t MARKET -q 0.001
# Validation Error: Invalid symbol format: BTC. Expected format: XXXUSDT

# Invalid quantity
python cli.py order -s BTCUSDT -d BUY -t MARKET -q -0.001
# Validation Error: Quantity must be positive, got: -0.001
```

### 2. API Errors
```bash
# Insufficient balance
Binance API Error: Account has insufficient balance for requested action

# Invalid API credentials
Binance API Error: API-key format invalid

# Network timeout
Request timed out after 10 seconds
```

### 3. Connection Errors
```bash
# No internet connection
Failed to connect to Binance API
```

## Assumptions & Design Decisions

### 1. **Testnet Environment**
- All operations target Binance Futures Testnet (`https://testnet.binancefuture.com`)
- No real money is used

### 2. **Order Types**
- MARKET orders execute immediately at current market price
- LIMIT orders are placed with GTC (Good-Till-Cancel) time in force by default

### 3. **Input Validation**
- All inputs are validated before sending to API
- Symbols must follow XXXUSDT format (USDT-M futures)
- Quantities and prices must be positive numbers

### 4. **Error Handling Philosophy**
- Fail fast with clear error messages
- Log all errors for debugging
- Never expose API secrets in logs or console output

### 5. **Logging Strategy**
- New log file for each session (timestamped)
- DEBUG level in files (includes all API calls)
- INFO level in console (user-friendly messages)

### 6. **CLI Design**
- Confirmation prompt before placing orders (safety measure)
- Colored output for better readability
- Structured output with clear sections

## Security Best Practices

⚠️ **Important Security Notes:**

1. **Never commit API credentials** to version control
2. **Use `.env` file** for credentials (add `.env` to `.gitignore`)
3. **Testnet only** - this bot is designed for testnet, not production
4. **API key permissions** - ensure your API key has only necessary permissions
5. **Log file security** - logs contain sensitive API responses; don't share them publicly

## Troubleshooting

### Issue: "API credentials not found"
**Solution:** Ensure you've set environment variables or created a `.env` file with your API credentials.

### Issue: "API connectivity failed"
**Solution:** 
- Check your internet connection
- Verify API credentials are correct
- Ensure you're using testnet credentials (not production)

### Issue: "Invalid symbol"
**Solution:** Ensure symbol follows XXXUSDT format (e.g., BTCUSDT, ETHUSDT)

### Issue: "Insufficient balance"
**Solution:** 
- Go to Binance Futures Testnet
- Request test funds from the faucet
- Wait for test funds to be credited

## Development

### Running Tests

```bash
# Test API connection
python cli.py test

# Test market order
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001

# Test limit order
python cli.py order -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 50000
```

### Code Quality

The codebase follows Python best practices:
- PEP 8 style guide
- Type hints for better IDE support
- Docstrings for all functions and classes
- Separation of concerns (client, business logic, CLI)
- Comprehensive error handling

## API Reference

### Binance Futures Testnet
- **Base URL:** `https://testnet.binancefuture.com`
- **Documentation:** https://binance-docs.github.io/apidocs/futures/en/

### Endpoints Used
- `GET /fapi/v1/ping` - Test connectivity
- `GET /fapi/v1/time` - Server time
- `GET /fapi/v2/account` - Account information
- `POST /fapi/v1/order` - New order
- `GET /fapi/v1/order` - Query order
- `DELETE /fapi/v1/order` - Cancel order
- `GET /fapi/v1/openOrders` - Current open orders

## Support

For issues or questions:
1. Check the logs in `logs/` directory
2. Verify API credentials are correct
3. Ensure you're connected to the internet
4. Review the Binance Futures API documentation

## License

This project is provided as-is for educational and testing purposes.

## Disclaimer

⚠️ **This bot is for TESTNET use only.** Do not use with real funds or production API credentials. Trading cryptocurrencies carries risk. This is a demonstration project and should not be used for actual trading without proper testing, risk management, and security audits.
