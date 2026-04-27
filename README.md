# Crypto Trading Bot (Internship Assignment)

This project is a simplified **Crypto Trading Bot** built in Python for the Binance Futures Testnet.  
It was developed as part of the internship selection process.

## ✅ Features
- Place **Market Orders** (Buy/Sell)
- Place **Limit Orders**
- Place **Stop-Limit Orders** (Bonus Feature)
- Track **balance** and executed trades
- **Logging** of all actions in `trading_bot.log`
- **Error handling** and input validation
- Modular, reusable `BasicBot` class

## 🛠️ Technologies Used
- Python 3
- [python-binance](https://github.com/sammchardy/python-binance) library (for API structure)
- Logging module for trade logs

## 📂 Project Structure
├── trading_bot.py # Main script
├── requirements.txt # Python dependencies
├── trading_bot.log # Auto-generated log file
└── README.md # Project documentation

## ▶️ How to Run

1.  **Clone this repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/trading-bot.git
   cd trading-bot
   ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the bot**
    ```bash
    python trading_bot.py
    ```

5.  **Interact with the CLI Menu to place orders**