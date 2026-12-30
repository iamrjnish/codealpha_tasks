"""
CodeAlpha Python Programming Internship - Task 2: Stock Portfolio Tracker

Calculates total investment value based on hardcoded stock prices
and optionally saves the portfolio summary to a .txt or .csv file.
"""

import csv
import os

# Hardcoded dictionary of stock prices (USD per share)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 175,
    "NVDA": 480,
    "META": 320,
}


def display_available_stocks():
    """Print available stocks and their predefined prices."""
    print("\nAvailable Stocks & Prices:")
    print("-" * 28)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} : ${price:>6.2f}")
    print("-" * 28)


def get_portfolio():
    """Prompt the user to enter stock symbols and quantities."""
    portfolio = {}

    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not available. Choose from: {', '.join(STOCK_PRICES.keys())}")
            continue

        qty_input = input(f"Enter quantity for {symbol}: ").strip()
        if not qty_input.isdigit() or int(qty_input) <= 0:
            print("Please enter a valid positive whole number for quantity.")
            continue

        quantity = int(qty_input)
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_summary(portfolio):
    """Build itemized rows and calculate total investment value."""
    rows = []
    total_value = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total_value += value
        rows.append((symbol, quantity, price, value))

    return rows, total_value


def display_summary(rows, total_value):
    """Display the portfolio breakdown table and total value."""
    print("\n" + "=" * 50)
    print("              PORTFOLIO SUMMARY")
    print("=" * 50)
    print(f"{'Stock':<10}{'Qty':>8}{'Price ($)':>14}{'Value ($)':>16}")
    print("-" * 50)
    for symbol, quantity, price, value in rows:
        print(f"{symbol:<10}{quantity:>8}{price:>14.2f}{value:>16.2f}")
    print("-" * 50)
    print(f"{'TOTAL INVESTMENT':<32}{total_value:>16.2f}")
    print("=" * 50)


def save_to_txt(rows, total_value, filepath):
    """Save the portfolio summary to a plain text file."""
    with open(filepath, "w", encoding="utf-8") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=" * 50 + "\n")
        file.write(f"{'Stock':<10}{'Qty':>8}{'Price ($)':>14}{'Value ($)':>16}\n")
        file.write("-" * 50 + "\n")
        for symbol, quantity, price, value in rows:
            file.write(f"{symbol:<10}{quantity:>8}{price:>14.2f}{value:>16.2f}\n")
        file.write("-" * 50 + "\n")
        file.write(f"{'TOTAL INVESTMENT':<32}{total_value:>16.2f}\n")
        file.write("=" * 50 + "\n")


def save_to_csv(rows, total_value, filepath):
    """Save the portfolio summary to a CSV file."""
    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price ($)", "Value ($)"])
        for symbol, quantity, price, value in rows:
            writer.writerow([symbol, quantity, f"{price:.2f}", f"{value:.2f}"])
        writer.writerow(["TOTAL", "", "", f"{total_value:.2f}"])


def main():
    print("=== Stock Portfolio Tracker ===")
    display_available_stocks()

    portfolio = get_portfolio()
    if not portfolio:
        print("\nNo stocks entered. Exiting tracker.")
        return

    rows, total_value = calculate_summary(portfolio)
    display_summary(rows, total_value)

    choice = input("\nSave summary to a file? (txt / csv / no): ").strip().lower()
    script_dir = os.path.dirname(os.path.abspath(__file__))

    if choice == "txt":
        filepath = os.path.join(script_dir, "portfolio_summary.txt")
        save_to_txt(rows, total_value, filepath)
        print(f"Summary saved to {filepath}")
    elif choice == "csv":
        filepath = os.path.join(script_dir, "portfolio_summary.csv")
        save_to_csv(rows, total_value, filepath)
        print(f"Summary saved to {filepath}")
    else:
        print("Summary not saved. Done!")


if __name__ == "__main__":
    main()
