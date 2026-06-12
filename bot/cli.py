import argparse

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:

        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        print("\nORDER SUMMARY")
        print("-----------------------")
        print(f"Symbol : {args.symbol}")
        print(f"Side   : {args.side}")
        print(f"Type   : {args.type}")
        print(f"Qty    : {args.quantity}")

        if args.type.upper() == "MARKET":

            response = place_market_order(
                args.symbol,
                args.side,
                args.quantity
            )

        else:

            if not args.price:
                raise ValueError(
                    "Price is required for LIMIT orders"
                )

            response = place_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print("\nSUCCESS")
        print("Order ID :", response.get("orderId"))
        print("Status   :", response.get("status"))

    except Exception as e:

        print("\nFAILED")
        print(str(e))


if __name__ == "__main__":
    main()