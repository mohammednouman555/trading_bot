import logging
from datetime import datetime

# ------------------------------
# Logging Setup
# ------------------------------
logging.basicConfig(
    filename="trading_bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BasicBot:
    def __init__(self, balance=10000):
        """
        Initialize the bot with a starting balance and empty positions.
        """
        self.balance = balance  # Start with 10,000 USDT
        self.positions = []

    def place_order(self, side, order_type, quantity=1, price=None):
        """
        Place an order (market or limit).
        :param side: "buy" or "sell"
        :param order_type: "market" or "limit"
        :param quantity: BTC quantity
        :param price: execution price (for limit orders)
        """
        try:
            if order_type == "market":
                # Simulated current price
                execution_price = 111000

                if side.lower() == "buy":
                    cost = execution_price * quantity
                    if self.balance >= cost:
                        self.balance -= cost
                        self.positions.append({
                            "side": "BUY",
                            "price": execution_price,
                            "qty": quantity
                        })
                        logging.info(f"BUY {quantity} BTC at {execution_price}")
                        print(f"✅ Market BUY {quantity} BTC at {execution_price} USDT")
                    else:
                        raise ValueError("Insufficient balance to buy")

                elif side.lower() == "sell":
                    if self.positions:
                        position = self.positions.pop()
                        profit = (execution_price - position["price"]) * position["qty"]
                        self.balance += execution_price * quantity
                        logging.info(f"SELL {quantity} BTC at {execution_price}, Profit={profit}")
                        print(f"✅ Market SELL {quantity} BTC at {execution_price} USDT | Profit: {profit}")
                    else:
                        raise ValueError("No BTC available to sell")

            elif order_type == "limit":
                if price is None:
                    raise ValueError("Limit orders need a price")
                logging.info(f"LIMIT {side.upper()} {quantity} BTC at {price}")
                print(f"📌 Limit {side.upper()} order placed at {price} for {quantity} BTC")

        except Exception as e:
            logging.error(f"Error placing order: {e}")
            print(f"❌ Error: {e}")

    def show_balance(self):
        """
        Display current balance.
        """
        print(f"💰 Current Balance: {self.balance} USDT")
        logging.info(f"Checked balance: {self.balance} USDT")

    def stop_limit_order(self, side, stop_price, limit_price, quantity=1):
        """
        (Bonus Feature) Place a Stop-Limit order.
        """
        try:
            logging.info(f"STOP-LIMIT {side.upper()} {quantity} BTC | Stop={stop_price}, Limit={limit_price}")
            print(f"📌 Stop-Limit {side.upper()} order placed: Stop={stop_price}, Limit={limit_price}, Qty={quantity}")
        except Exception as e:
            logging.error(f"Error placing stop-limit: {e}")
            print(f"❌ Error: {e}")


# ------------------------------
# Command Line Interface
# ------------------------------
if __name__ == "__main__":
    bot = BasicBot()

    while True:
        print("\n--- Trading Bot Menu ---")
        print("1. Place Market Order")
        print("2. Place Limit Order")
        print("3. Place Stop-Limit Order (Bonus)")
        print("4. Show Balance")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            side = input("Enter side (buy/sell): ")
            qty = float(input("Enter quantity (BTC): "))
            bot.place_order(side, "market", quantity=qty)

        elif choice == "2":
            side = input("Enter side (buy/sell): ")
            qty = float(input("Enter quantity (BTC): "))
            price = float(input("Enter limit price (USDT): "))
            bot.place_order(side, "limit", price=price, quantity=qty)

        elif choice == "3":
            side = input("Enter side (buy/sell): ")
            qty = float(input("Enter quantity (BTC): "))
            stop_price = float(input("Enter stop price (USDT): "))
            limit_price = float(input("Enter limit price (USDT): "))
            bot.stop_limit_order(side, stop_price, limit_price, quantity=qty)

        elif choice == "4":
            bot.show_balance()

        elif choice == "5":
            print("👋 Exiting bot...")
            break

        else:
            print("Invalid choice, try again.")
