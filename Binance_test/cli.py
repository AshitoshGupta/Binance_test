import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--qty", type=float, required=True)
parser.add_argument("--price", type=float)
parser.add_argument("--stop", type=float, help="Stop price for stop-limit order")

args = parser.parse_args()

validate_side(args.side)
validate_order_type(args.type)

API_KEY = "Your_api_key_here"
API_SECRET = "Your_api_secret_here"

client = get_client(API_KEY, API_SECRET)

order = place_order(
    client,
    args.symbol,
    args.side,
    args.type,
    args.qty,
    args.price
)

print("\nOrder Request Summary")
print(f"Symbol: {args.symbol}")
print(f"Side: {args.side}")
print(f"Type: {args.type}")
print(f"Quantity: {args.qty}")

print("\nOrder Response Details")

if order:
    print(f"Order ID: {order.get('orderId')}")
    print(f"Status: {order.get('status')}")
    print(f"Executed Quantity: {order.get('executedQty')}")
    print(f"Average Price: {order.get('avgPrice')}")
else:
    print("Order failed.")