MENU = {
    "espresso": {
        "ingredients": {"water": 50, "milk": 0, "coffee": 18},
        "cost": 1.50,
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": 2.50,
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": 3.00,
    },
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0.0
budget = 10.0


def is_resource_sufficient(order_resources):
    """Returns True when order can be made, False if ingredients are insufficient."""
    for item in order_resources:
        if resources[item] < order_resources[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True


def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    try:
        total = int(input("How many quarters?: ") or 0) * 0.25
        total += int(input("How many dimes?: ") or 0) * 0.10
        total += int(input("How many nickels?: ") or 0) * 0.05
        total += int(input("How many pennies?: ") or 0) * 0.01
        return round(total, 2)
    except ValueError:
        print("Invalid coin input. Treating payment as $0.00.")
        return 0.0


def is_transaction_successful(user_payment, drink_cost):
    """Returns True when payment is accepted, or False if money is insufficient."""
    if user_payment >= drink_cost:
        change = round(user_payment - drink_cost, 2)
        print(f"Here is ${change:.2f} in change.")
        global profit
        profit = round(profit + drink_cost, 2)
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False


def make_coffee(drink_name, drink_ingredients):
    """Deduct the required ingredients from the resources."""
    for item in drink_ingredients:
        resources[item] -= drink_ingredients[item]
    print(f"Here is your {drink_name} ☕. Enjoy!")


while True:
    choice = input("What would you like to order (espresso | latte | cappuccino)?: ").strip().lower()
    if choice == "off":
        break
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit:.2f}")
        print(f"Your remaining budget: ${budget:.2f}")
    elif choice in MENU:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            cost = drink["cost"]
            if budget < cost:
                print(f"Sorry, you only have ${budget:.2f} left in your pocket—not enough for a {choice}.")
                continue

            payment = process_coins()
            if payment > budget:
                print(f"You tried to insert ${payment:.2f}, but you only have ${budget:.2f} in your pocket!")
                continue

            if is_transaction_successful(payment, cost):
                budget = round(budget - cost, 2)
                print(f"You have ${budget:.2f} left in your pocket.")
                make_coffee(choice, drink["ingredients"])
    else:
        print("Invalid selection. Please choose espresso, latte, or cappuccino.")
        