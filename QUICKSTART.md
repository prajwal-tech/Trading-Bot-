# Quick Start Guide

## 30-Second Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set API credentials:**
   ```bash
   export BINANCE_API_KEY='your_testnet_api_key'
   export BINANCE_API_SECRET='your_testnet_api_secret'
   ```

3. **Test connection:**
   ```bash
   python cli.py test
   ```

4. **Place your first order:**
   ```bash
   python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001
   ```

## Common Commands

```bash
# Market buy
python cli.py order -s BTCUSDT -d BUY -t MARKET -q 0.001

# Limit sell
python cli.py order -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2500

# View positions
python cli.py positions

# View open orders
python cli.py orders
```

## Troubleshooting

**Can't connect?**
- Check your API credentials
- Verify you're using testnet credentials (not production)
- Ensure internet connection is active

**Need test funds?**
- Go to https://testnet.binancefuture.com/
- Use the faucet to get test USDT

## Get Help

```bash
python cli.py --help           # General help
python cli.py order --help     # Order command help
```

## Check Logs

All operations are logged to `logs/` directory with full API request/response details.
