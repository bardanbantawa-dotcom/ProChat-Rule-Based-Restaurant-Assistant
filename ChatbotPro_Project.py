class ProChatbot:

    def __init__(self):
        # constant attributes
        self.greet = {
            "Hi",
            "Hello",
            "Hey",
            "Howdy",
            "Greetings",
            "What’s up?",
            "Good morning",
            "Good afternoon",
        }

        self.info_dictionary = {
            "hours": "We are open from 9 AM to 5 PM, Monday to Friday.",
            "location": "We are located at 696 Main Street.",
            "contact": "You can contact us at 555-444-267 or email support.customer@gmail.com.",
            "services": "We serve hot and great pizzas",
            "offer": "Buy 2 get 1 free( ONLY IN WEEKENDS )\n\n3$ off on each pizza you choose only on sundays",
            "appointment": "You can book an appointment by calling 555-1234 or using our website.",
        }

        self.main_menu = {
            1: "Large Cheese Pizza ",
            2: "Pepperoni Pizza ",
            3: "Meat Lovers Pizza ",
            4: "Veggie Lovers Pizza ",
            5: "Hawaiian Pizza ",
        }

        self.topping_menu = {
            1: "chicken ",
            2: "mushroom ",
            3: "olive ",
            4: "Extra Cheese ",
            5: "Onions ",
            6: "Green Peppers ",
            7: "Jalapeños",
            8: "Sausage",
        }

        self.pizza_price = {1: 9.99, 2: 11.99, 3: 13.99, 4: 9.99, 5: 12.99}

        self.topping_price = {1: 4, 2: 4, 3: 4, 4: 2, 5: 2, 6: 2, 7: 3, 8: 4}

        self.receipt = ["receipt", "bill", "total"]

        # these are dynamic i.e change while chatting
        self.choices = []
        self.quantities = []
        self.toppings = []
        self.Discount_applied = False
        self.user_name = ""

    # METHODS INSIDE PROCHAT

    def greet_user(self):
        print("\n        WELCOME TO SLICE OF HEAVEN ! I AM PRO CHAT.         ")
        print("\nPro Chat: Hey there!! What can I call you? ")
        ask_user = input("\nYou: ")

        with open("chat.txt", "w") as f:
            f.write(ask_user)

        print("\nPro Chat: Hello", ask_user, "How Can I assist you")
        return ask_user

    def menu_show(self):
        menu = """
         ----- Pizza's -----
         1 : Large Cheese Pizza ---- $9.99
         2 : Pepperoni Pizza ---- $11.99
         3 : Meat Lovers Pizza ---- $13.99
         4 : Veggie Lovers Pizza ---- $9.99
         5 : Hawaiian Pizza ---- $12.99
         
         -----Toppings-----
         1: chicken ---- $4
         2: mushroom ---- $4
         3: olive ---- $4
         4: Extra Cheese ---- $2
         5: Onions ---- $2
         6: Green Peppers ---- $2
         7: Jalapeños ---- $3
         8: Sausage ---- $4
        """
        print(menu)

    def user_order(self):
        while True:
            print("\nWould you like to order anything? Please answer 'yes' or 'no'")
            U_reply = input("\nYou:").lower().strip()
            if U_reply == "yes":
                while True:
                    try:
                        print(
                            "\nPro Chat: Which Pizza would you like to order? Please Type in number"
                        )
                        choice = int(input("\nYou:"))

                        if choice == 5:  # choice 5 is not allowed to order
                            print(
                                "\nPro Chat: Sorry, You cannot order this pizza. Anything else? (Please type yes or no)"
                            )
                            # Pizza 5 is out of stock

                            while True:
                                user = input("\nYou:").lower()
                                if user == "yes":
                                    break  # asks again for pizza choice to user
                                elif user == "no":
                                    print(
                                        "\nPro Chat: What else would you like to ask me?"
                                    )
                                    return False  # no order placed
                                else:
                                    print("\nPro Chat: Please Type 'yes' or 'no' only.")
                            continue

                        # if ordered pizza (1-4)
                        while True:
                            print(
                                "\nPro Chat: How many pizzas would you like for this type?"
                            )
                            quantity = int(input("\nYou: "))

                            if quantity <= 0:
                                print("\nPlease enter a positive number for quantity.")
                                continue
                            elif quantity > 5:
                                print("\nPlease enter number between 1-5")
                                continue

                            # adding quantity and choice in list
                            self.quantities.append(quantity)
                            self.choices.append(choice)
                            self.toppings.append(
                                []
                            )  # this adds another empty list inside the main topping list
                            # for each pizza it has its own topping which will be stored in this list
                            # adding topping
                            while True:
                                print(
                                    "\nPro Chat: Would You like to add some toppings as well?(yes/no)"
                                )
                                ask_topping = input("\nYou: ")
                                while True:
                                    if ask_topping == "yes":
                                        try:

                                            print(
                                                "\nPro Chat: Which topping would you like to add? "
                                            )
                                            choose_topping = int(input("\nYou: "))
                                            if (1 > choose_topping) or (
                                                choose_topping > 8
                                            ):
                                                print(
                                                    "\nPro Chat: Please choose valid topping."
                                                )
                                                continue
                                            self.toppings[-1].append(choose_topping)

                                            """ valid input will add to topping. Here main idea is making a list
                                            of toppings per pizza which will go in empty list inside the main list
                                            and -1 makes that toppings go to the last list every time.
                                            """
                                            print("\nPro Chat: Topping added...")

                                        except ValueError:
                                            print(
                                                "Pro Chat: Please enter numbers only."
                                            )

                                        print(
                                            "\nPro Chat: Do you wanna add more toppings?(yes/no) "
                                        )
                                        ask_again = input("\nYou: ").lower().strip()

                                        if ask_again == "yes":
                                            continue
                                        elif ask_again == "no":
                                            break
                                        else:
                                            print(
                                                "\nPro Chat: Please enter only yes or no"
                                            )
                                            break

                                    elif ask_topping == "no":
                                        print("\nPro Chat: No toppings added...")
                                        break

                                    else:
                                        print("\nPro Chat: Please enter only yes or no")
                                        continue
                                break

                            # discount handling part
                            while True:
                                ask_user = input(
                                    "\nPro Chat: Do you have any discount coupon?(yes/no) "
                                )
                                if ask_user == "yes":
                                    print(
                                        "\nPro Chat: Please enter your discount coupon code:"
                                    )
                                    code = input("\nYou: ")

                                    if code == "Bardan2026":
                                        print("\nPro Chat: Discount has been applied.")
                                        self.Discount_applied = True
                                        break
                                    else:
                                        print("\nPro Chat: Invalid Code !")
                                        continue

                                elif ask_user == "no":
                                    self.Discount_applied = False
                                    break
                                else:
                                    print("\nPro Chat: Please enter only yes or no")
                                    continue
                            print(
                                "\nPro Chat: You have a great choice! Your order has been placed."
                            )
                            return True, self.Discount_applied  # order placed

                    except ValueError:
                        print("\nPro Chat: Please enter a valid number")

            elif U_reply == "no":
                print("\nPro Chat: What else would you like to ask me?")
                return False, False  # this means user didnt ordered and no discount

            else:
                print("\nPlease type only yes or no.Thank You.")

    def order_summary(self):
        print("\n----- Your Order Summary -----")
        for i, (user_choice, qty) in enumerate(
            zip(self.choices, self.quantities), start=1
        ):
            print(f"\n{i}. {qty} x {self.main_menu[user_choice]}")
        print("\n--Toppings--")
        for i, user_topping in enumerate(self.toppings, start=1):
            print(f"\nFor pizza {i}:")
            for pizza_topping in user_topping:
                print(f"\n{self.topping_menu[pizza_topping]}")
        print("\n-------------------------------")

    def calc_total(self):  # total if order multiple pizzas
        total = 0

        for i, (user_choice, qty) in enumerate(
            zip(self.choices, self.quantities)
        ):  # zip lets combine two lists
            topping_total = 0  # resets for each pizza
            for pizza_topping in self.toppings[i]:
                topping_total += self.topping_price[pizza_topping]
            item_total = (qty) * (
                self.pizza_price[user_choice] + topping_total
            )  # pizza+topping * qty
            total += item_total  # total for all the pizza user ordered

        if self.Discount_applied:
            Dis_total = total - (0.1 * total)  # 10% discount
            return (
                total,
                Dis_total,
            )  # these return total before discount and after discount
        else:
            return total, total  # no discount applied so total before and after same

    def calc_tax(self, amount_to_total):
        tax = amount_to_total * 0.09  # lets say 9% tax
        return tax

    def handle_info_of_resturant(self, ask):
        for key in self.info_dictionary:
            if key in ask:
                return f"\nPro Chat: {self.info_dictionary[key]}"
        return

    def handle_receipt(self, ask_user):
        if self.choices == []:
            print("\nPro Chat: You have no order till now.")
            return

        print(f"\n------ Final Receipt for {ask_user} ------")
        for user_choice, qty in zip(self.choices, self.quantities):
            print(f"\n {qty} x {self.main_menu[user_choice]}")
        for i, user_topping in enumerate(self.toppings, start=1):
            print(f"\nToppings for pizza {i}")
            for pizza_topping in user_topping:
                print(f"\n{self.topping_menu[pizza_topping]}")
        Total, Discount_total = self.calc_total()  # calling total here for billing
        if self.Discount_applied:
            Tax = self.calc_tax(Discount_total)  # calling tax for Discount total
            print(f"\nYour Total after 10% discount is ${Discount_total:.2f}")
            print(f"\nYour Tax will be ${Tax:.2f}")
            print(
                f"\nYour Total after applied tax will be ${(Discount_total + Tax):.2f}"
            )
        else:
            Tax = self.calc_tax(Total)  # calling for total
            print(f"\nYour Total till now is ${Total:.2f}")
            print(f"\nYour Tax will be ${Tax:.2f}")
            print(f"\nYour Total after applied tax will be ${(Total + Tax):.2f}")

    def start_pro_chat(self):  # the main method

        ask_user = self.greet_user()  # calling greet_user function
        ordered = False

        while True:
            ask = input("\nYou: ").lower()
            if ask == "exit":
                print("\nHave a great time :)")
                return

            response = False  # this tracks all the response of user

            # Check for receipt request first (highest priority first) else there will be bug
            if any(word in ask for word in self.receipt):
                self.handle_receipt(ask_user)
                response = True  # True response and continue so on

            # Greetings
            if any(greeting.lower() in ask for greeting in self.greet):
                print(
                    f"\nPro Chat: Hello {ask_user}! I am Pro Chat, Your personal assistant."
                )
                response = True

            # Info requests
            info_result = self.handle_info_of_resturant(ask)
            if info_result:
                print(info_result)
                response = True

            # Menu or order request
            if "menu" in ask or "order" in ask or "add" in ask:
                self.menu_show()
                ordered, self.Discount_applied = self.user_order()
                response = True

            if ordered:  # this automatically shows the summary if user orders anything
                self.order_summary()
                ordered = False  # This resets the order summary for next order
                response = True

            # Other questions
            if "summary" in ask:
                self.order_summary()
                response = True

            if "name" in ask:
                print(
                    f"\nPro Chat: Hey {ask_user} my name is Pro Chat and I am in developing phase."
                )
                response = True

            if "help" in ask:
                print(
                    "\nPro Chat: I can help you with some simple questions. Try asking me something."
                )
                response = True

            if "thank" in ask:  # if user input thank you program crash so thank
                print(f"\nPro Chat: You're Welcome {ask_user}")
                response = True

            if "bye" in ask:
                print(
                    f"\n Pro Chat: Bye!! Have a great day {ask_user}. Tell me if u need anything"
                )
                response = True

            if (
                not response
            ):  # response = False if there is no response then chat pro will print this
                print("\nPro Chat: I am sorry, I can't understand!")


User_1 = ProChatbot()
User_1.start_pro_chat()
