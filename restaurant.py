#This program prompts a customer to order menu items and calculates their total


#displays menu
def display_menu():
    menu ={
        "King Cake Slice" : 4.95, 
        "Croissant" : 3.95,
        "Catfish Po-boy" : 14.95,
        "Roast Beef Po-boy" :  13.95,
        "Sausage Po-boy" : 12.95,
        "Gumbo" : 5.95,
        "Crawfish Pie(By the slice)" : 3.65
    }

    print("Menu:")
    for items, price in menu.items():
        print(f"- {menu}:${price:.2f}")
        return menu
    
#prompts the customer to enter the menu items they would like to select
def get_user_selection(menu):
    order = {}
    while True:
        item = input("What would you like to order? Type the name of the menu items, or 'done' when complete : ")
        if item == 'Done': 
            break
        if item in menu:
            quantity = int(input(f"Quantity: "))
            order[item] = order.get(item,0) + quantity
        else: print("Sorry I don't understand, try again")
        return order
#calculating the total for the users order
def calculate_total(order,menu): 
    subtotal = sum(menu[item]*quantity for item, quantity in order.items())
    total = subtotal
    return subtotal

def main():
    menu = display_menu()
    order = get_user_selection(menu)
    if not order:
        print("No items were ordered.")
        return
    subtotal = calculate_total(order,menu)

#displays the bill for the customer
    print(f"Your total is: ${subtotal:.2f}")

if __name__ == '__main__':
    main()

#amount of sales tax was not specified in the question or example given, so I did not add it. 