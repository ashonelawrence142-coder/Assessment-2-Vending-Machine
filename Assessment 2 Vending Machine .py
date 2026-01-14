# START WITH BIG DICTIONARY - **42 ITEMS** ACROSS 7 GROUPS
products = {
    # HOT DRINKS GROUP (6 items)
    "H1": {"name": "Espresso", "price": 2.50, "stock": 20, "group": "Hot Drinks"},
    "H2": {"name": "Cappuccino", "price": 3.00, "stock": 18, "group": "Hot Drinks"},
    "H3": {"name": "Latte", "price": 3.20, "stock": 15, "group": "Hot Drinks"},
    "H4": {"name": "Hot Chocolate", "price": 2.80, "stock": 22, "group": "Hot Drinks"},
    "H5": {"name": "Green Tea", "price": 2.00, "stock": 25, "group": "Hot Drinks"},
    "H6": {"name": "Black Tea", "price": 1.80, "stock": 28, "group": "Hot Drinks"}, 
    
    # COLD DRINKS GROUP (8 items)
    "C1": {"name": "Coca-Cola", "price": 1.80, "stock": 30, "group": "Cold Drinks"},
    "C2": {"name": "Diet Coke", "price": 1.80, "stock": 25, "group": "Cold Drinks"},
    "C3": {"name": "Sprite", "price": 1.80, "stock": 28, "group": "Cold Drinks"},
    "C4": {"name": "Fanta", "price": 1.80, "stock": 22, "group": "Cold Drinks"},
    "C5": {"name": "Still Water", "price": 1.20, "stock": 35, "group": "Cold Drinks"},
    "C6": {"name": "Sparkling Water", "price": 1.40, "stock": 20, "group": "Cold Drinks"},
    "C7": {"name": "Orange Juice", "price": 2.20, "stock": 18, "group": "Cold Drinks"},
    "C8": {"name": "Apple Juice", "price": 2.20, "stock": 24, "group": "Cold Drinks"},
    
    # CHOCOLATE GROUP (7 items) - ADDED 1 MORE
    "CH1": {"name": "Dairy Milk", "price": 1.50, "stock": 24, "group": "Chocolate"},
    "CH2": {"name": "Galaxy", "price": 1.60, "stock": 22, "group": "Chocolate"},
    "CH3": {"name": "Snickers", "price": 1.40, "stock": 26, "group": "Chocolate"},
    "CH4": {"name": "Twix", "price": 1.30, "stock": 28, "group": "Chocolate"},
    "CH5": {"name": "KitKat", "price": 1.20, "stock": 30, "group": "Chocolate"},
    "CH6": {"name": "Aero", "price": 1.40, "stock": 20, "group": "Chocolate"},
    "CH7": {"name": "Mars Bar", "price": 1.35, "stock": 23, "group": "Chocolate"},
    
    # BISCUITS GROUP (6 items)
    "B1": {"name": "Digestives", "price": 1.20, "stock": 25, "group": "Biscuits"},
    "B2": {"name": "Custard Creams", "price": 1.20, "stock": 28, "group": "Biscuits"},
    "B3": {"name": "Hobnobs", "price": 1.40, "stock": 22, "group": "Biscuits"},
    "B4": {"name": "Jammie Dodgers", "price": 1.20, "stock": 26, "group": "Biscuits"},
    "B5": {"name": "Ginger Nuts", "price": 1.10, "stock": 30, "group": "Biscuits"},
    "B6": {"name": "Shortbread", "price": 1.50, "stock": 18, "group": "Biscuits"},
    
    # CRISPS GROUP (7 items) - ADDED 1 MORE
    "CR1": {"name": "Ready Salted", "price": 1.30, "stock": 32, "group": "Crisps"},
    "CR2": {"name": "Cheese Onion", "price": 1.30, "stock": 28, "group": "Crisps"},
    "CR3": {"name": "Salt Vinegar", "price": 1.30, "stock": 25, "group": "Crisps"},
    "CR4": {"name": "Prawn Cocktail", "price": 1.30, "stock": 24, "group": "Crisps"},
    "CR5": {"name": "BBQ", "price": 1.40, "stock": 26, "group": "Crisps"},
    "CR6": {"name": "Roast Chicken", "price": 1.30, "stock": 22, "group": "Crisps"},
    "CR7": {"name": "Smoked Bacon", "price": 1.35, "stock": 20, "group": "Crisps"},
    
    # GUM GROUP (6 items) - ADDED 2 MORE
    "G1": {"name": "Extra Spearmint", "price": 0.80, "stock": 40, "group": "Gum"},
    "G2": {"name": "Orbit Fruit", "price": 0.80, "stock": 35, "group": "Gum"},
    "G3": {"name": "Tic Tacs Mint", "price": 0.90, "stock": 38, "group": "Gum"},
    "G4": {"name": "Tic Tacs Orange", "price": 0.90, "stock": 32, "group": "Gum"},
    "G5": {"name": "Extra Peppermint", "price": 0.80, "stock": 36, "group": "Gum"},
    "G6": {"name": "Mentos Pure Fresh", "price": 0.85, "stock": 34, "group": "Gum"}
}

# [REST OF THE FUNCTIONS REMAIN EXACTLY THE SAME - NO CHANGES NEEDED]
# FUNCTION 1: GROUP AND DISPLAY ITEMS BY CATEGORY
def show_menu():
    print("\n" + "="*60)
    print("        VENDING MACHINE - **42 ITEMS**")
    print("="*60)
    
    # GROUP BY CATEGORY using dictionary
    groups = {}
    for code, info in products.items():
        group_name = info["group"]
        if group_name not in groups:
            groups[group_name] = []
        groups[group_name].append((code, info))
    
    # DISPLAY EACH GROUP
    for group_name, items in groups.items():
        print(f"\n    {group_name.upper()} ({len(items)} items)")
        print("   " + "-"*45)
        for code, info in items:
            stock = " " if info["stock"] > 0 else " "
            print(f"   {stock} {code:<4} {info['name']:<20} £{info['price']:>5.2f}")
        print()
    print("   Q - Quit")
    print("="*60)

# [ALL OTHER FUNCTIONS IDENTICAL - get_money(), calculate_change(), show_change(), main()]
def get_money():
    while True:
        try:
            money = float(input("\n INSERT MONEY (£): "))
            if money <= 0:
                print(" Money must be more than zero!")
            else:
                return money
        except:
            print(" Please enter a valid amount like 2.50")

def calculate_change(money_paid, price):
    change = money_paid - price
    
    if change < 0:
        return 0, []
    
    coins = [2.00, 1.00, 0.50, 0.20, 0.10, 0.05, 0.02, 0.01]
    change_coins = []
    
    remaining = change
    for coin in coins:
        if remaining >= coin:
            count = int(remaining / coin)
            change_coins.extend([coin] * count)
            remaining -= count * coin
            if remaining < 0.01:
                break
    
    return round(change, 2), change_coins

def show_change(change_amount, coins):
    print(f"\n YOUR CHANGE: £{change_amount:.2f}")
    print("   Coins returned:")
    
    coin_counts = {}
    for coin in coins:
        if coin not in coin_counts:
            coin_counts[coin] = 0
        coin_counts[coin] += 1
    
    for coin, count in coin_counts.items():
        print(f"   £{coin:>5.2f} x {count:2d} = £{coin*count:>5.2f}")

def main():
    total_spent = 0
    
    while True:
        show_menu()
        
        code = input("\n ENTER CODE: ").upper()
        
        if code == "Q":
            print(f"\n Thanks! Total spent: £{total_spent:.2f}")
            break
        elif code not in products:
            print(" CODE NOT FOUND!")
            continue
        elif products[code]["stock"] == 0:
            print(" OUT OF STOCK!")
            continue
        
        item = products[code]
        print(f"\n You chose: {item['name']} - £{item['price']:.2f}")
        
        money = get_money()
        if money < item["price"]:
            print(" NOT ENOUGH MONEY!")
            continue
        
        products[code]["stock"] -= 1
        change_amount, change_coins = calculate_change(money, item["price"])
        
        print(f"\n DELIVERING: {item['name']}")
        show_change(change_amount, change_coins)
        
        total_spent += item["price"]
        print(f"   Stock remaining: {products[code]['stock']}")
        print("\n" + "-"*60)

if __name__ == "__main__":
    main()