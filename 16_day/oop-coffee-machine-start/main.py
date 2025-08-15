from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
menu = Menu()

is_on = True
while is_on:
    prompt = input("What would you like? (espresso/latte/cappuccino): ")
    if prompt == "report":
        coffee_maker.report()
        money_machine.report()
    elif prompt == "off":
        print("Coffee machine turned off.")
        is_on = False
    else:
        if menu.find_drink(prompt):
            #find_drink(order_name)
            # Parameter order_name: (str) The name of the drinks order.
            # Searches the menu for a particular drink by name. Returns a MenuItem object if it exists,
            # otherwise returns None.
            drink = menu.find_drink(prompt)
            if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                    # make_coffee(order)
                    # Parameter order: (MenuItem) The MenuItem object to make.
                    # Deducts the required ingredients from the resources
                    coffee_maker.make_coffee(drink) # expects a menuitem parameter
        else:
            items = menu.get_items()
            print("Available items: {}".format(items))