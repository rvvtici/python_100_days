menu = {
    "espresso": {
        "ingredients": {
            "water" : 50,
            "coffee" : 18,
        },
        "cost" : 1.5,
    },
    "latte" : {
        "ingredients" : {
            "water" : 200,
            "milk" : 150,
            "coffee" : 24,
        },
        "cost" : 2.5
    },
    "cappuccino" : {
        "ingredients" : {
            "water" : 250,
            "coffee" : 24,
            "milk": 100,
        },
        "cost" : 3.0
    },
    "resources" : {
        "water" : 300,
        "coffee" : 200,
        "milk" : 100,
        "money" : float(0.0),
    }
}

def check_resources(prompt):
    for key in menu[prompt]["ingredients"]:
        if menu[prompt]["ingredients"][key] > menu["resources"][key]:
            print("Sorry, there is not enough {}.".format(key))
            return False
    return True
        
def check_in(prompt, quarters, dimes, nickles, pennies):
        money = (quarters * 0.25) + (dimes * 0.1) + (nickles * 0.05) + (pennies * 0.01)
        is_enough = float(money) >= menu[prompt]["cost"]
        return is_enough, money

def report():
    print("Water : {}ml".format(menu["resources"]["water"]))
    print("Coffee : {}g".format(menu["resources"]["coffee"]))
    print("Milk : {}ml".format(menu["resources"]["milk"]))
    print("Money : ${:.2f}".format(menu["resources"]["money"]))

while True:
    prompt = input("What would you like? (espresso/latte/cappuccino): ")
    if prompt == "report":
        report()
    elif prompt == "off":
        print("Coffee machine turned off.")
        break
    elif prompt == "espresso" or prompt == "cappuccino" or prompt == "latte":
        # if check_resources
        if not check_resources(prompt):
            break
        else:
            print("Please, insert coins.")
            quarters = float(input("How many quarters?: "))
            dimes = float(input("How many dimes?: "))
            nickles = float(input("How many nickles?: "))
            pennies = float(input("How many pennies?: "))
            if check_in(prompt, quarters, dimes, nickles, pennies):
                for key in menu[prompt]["ingredients"]:
                    menu["resources"][key] -= menu[prompt]["ingredients"][key] # subtrai ingredientes (ja sabe que tem suficiente)
                money = float(check_in(prompt, quarters, dimes, nickles, pennies)[1])
                change = money - (menu[prompt]["cost"])
                menu["resources"]["money"] += (money - change)                      # soma dinheiro nos recursos
                print("Here is ${:.2f} change.".format(change))
                print("Here is your {}. Enjoy!".format(prompt))
            else:
                print("Sorry, that's not enough money. Money refunded.")
                break