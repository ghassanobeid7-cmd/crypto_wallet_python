prices = {
    'btc': 50000,
    'eth': 4000,
    'sol': 200,
    'xrp': 1,
    'bnb': 300,
    'ada': 2,
    'sui': 0.5,
    'fil': 10,
    'doge': 0.2,
    'ltc': 150
}

wallet = {}
cash = float(input("Enter your initial cash balance ($): "))

while True: 
    print("Welcome to your crypto wallet. Choose an option:")
    print("1. add coin")
    print("2. remove coin")
    print("3. view all coins")
    print("4. search coin")
    print("5. balance")
    print("6. buy/sell coin")
    print("7. exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        coin_name = input("Enter the name of the coin: ").lower()
        coin_amount = float(input("Enter the amount of the coin: "))
        wallet[coin_name] = coin_amount       
        print(f"{coin_amount} {coin_name} added to your wallet.")
        print(wallet)
    elif choice == "2":
        coin_name = input("Enter the name of the coin to remove: ").lower()
        if coin_name in wallet:
            del wallet[coin_name]
            print(f"{coin_name} removed from your wallet.")
        else:
            print("Coin not found.")
    elif choice == "3":
        print("Your wallet:")
        print(wallet)
    elif choice == "4":
        coin_name = input("Enter coin name to search: ").lower()
        if coin_name in wallet:
            print(f"{coin_name}: {wallet[coin_name]}")
        else:
            print("Coin not found.")
    elif choice == "5":
        total_balance = 0
        for coin, amount in wallet.items():
            if coin in prices:
                total_balance += amount * prices[coin]
        print(f"Your wallet USD value: ${total_balance:.2f}")
        print(f"Cash balance: ${cash:.2f}")
    elif choice == "6":
        print("\n--- Buy/Sell Coin ---")
        action = input("Buy or Sell? (b/s): ").lower()
        coin_name = input("Coin name: ").lower()
        if coin_name not in prices:
            print("Coin not supported.")
        else:
            try:
                amount = float(input("Amount: "))
                cost = amount * prices[coin_name]
                if action == 'b':
                    if cash >= cost:
                        cash -= cost
                        wallet[coin_name] = wallet.get(coin_name, 0) + amount
                        print(f"Bought {amount} {coin_name}. Cash: ${cash:.2f}")
                    else:
                        print("Insufficient cash.")
                elif action == 's':
                    if coin_name in wallet and wallet[coin_name] >= amount:
                        wallet[coin_name] -= amount
                        cash += cost
                        if wallet[coin_name] <= 0:
                            del wallet[coin_name]
                        print(f"Sold {amount} {coin_name}. Cash: ${cash:.2f}")
                    else:
                        print("Insufficient amount in wallet.")
                else:
                    print("Invalid action (use b or s).")
            except ValueError:
                print("Invalid amount.")
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")

    print(f"Cash balance: ${cash:.2f}")
    input("Press Enter to continue...")

