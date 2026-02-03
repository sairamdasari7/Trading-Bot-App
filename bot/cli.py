
import argparse
from bot.client import BinanceFuturesClient
from bot.orders import OrderService

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    client = BinanceFuturesClient()
    service = OrderService(client)

    try:
        response = service.create_order(
            args.symbol, args.side, args.type, args.quantity, args.price
        )
        print("Order Success:", response.get("orderId"))
    except Exception as e:
        print("Order Failed:", str(e))

if __name__ == "__main__":
    main()
