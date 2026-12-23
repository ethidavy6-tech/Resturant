
user_coin = 200
food_menu = {"Wagyu bruger":{"price":45},
        "Fries":{"price":100},
        "Bread rolls":{"price":20},
        "Cake":{"price":60},
        "beef wellington":{"price":100},
        "potatoes":{"price":30}}
drinking_menu = {"Sodas":{"price":20},
                 "juice":{"price":30}}
print(food_menu)
print(drinking_menu)
user = input(f"You have seen the products and you have {user_coin} spend it but do not go over limit")
while user_coin > 0:
    choice = input("What do you want: ")
    for i in food_menu:
        if choice in i:
            user_coin -= food_menu[i]["price"]
            print(f"You chose{choice} and ur coins are {user_coin}")

    for i in drinking_menu:
        if choice in i:
            user_coin -= drinking_menu[i]["price"]
            print(f"Your coins are {user_coin} and you chose {choice}")
