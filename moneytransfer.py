# ----------------- DICTIONARY VERSION -----------------
def momo_menu_dict():
    # Keep asking until user enters the correct code
    user_code = input("Enter your money transfer code (*170#): ")
    while user_code != "*170#":
        print("Invalid code. Please try again.")
        user_code = input("Enter your money transfer code (*170#): ")

    print("\nCode accepted!")

    # Store menu options in a dictionary
    main_menu_dict = {
        "1": "Transfer Money",
        "2": "MoMoPay & PayBill",
        "3": "Airtime & Bundles",
        "4": "Allow Cash Out",
        "5": "Financial",
        "#": "Next",
        "0": "Cancel"
    }

    while True:
        print("\n--- Main Menu (Dictionary) ---")
        for key, value in main_menu_dict.items():
            print(f"{key}. {value}" if key not in ["#", "0"] else f"{key} {value}")

        choice = input("Select an option: ")

        if choice == "1":
            print("\n--Transfer Money--")
            transfer_dict = {
                "1": "MoMo User",
                "2": "Non MoMo User",
                "3": "Send with Care",
                "4": "Favorite",
                "5": "Other Network",
                "6": "Bank Account"
            }
            for key, value in transfer_dict.items():
                print(f"{key}. {value}")

            receiver = input("Enter the receiver's MoMo number: ")
            amount = input("Enter the amount of money: ")
            pin = input("Enter the PIN code to confirm: ")
            print(f"\n You have successfully transferred {amount} to {receiver}.")
            print("Transaction complete.")

        elif choice == "2":
            print("\n--MoMoPay & PayBill--")
            print("1. Pay with MoMoPay")
            print("2. Pay Bill")
            biller = input("Enter the biller/merchant name: ")
            amount = input("Enter amount to pay: ")
            pin = input("Enter your PIN to confirm: ")
            print(f"\n Payment of {amount} to {biller} successful!")

        elif choice == "3":
            print("\n--Airtime & Bundles--")
            print("1. Buy Airtime")
            print("2. Buy Data Bundle")
            number = input("Enter phone number: ")
            amount = input("Enter amount: ")
            pin = input("Enter PIN to confirm: ")
            print(f"\n You have successfully recharged {number} with {amount}.")

        elif choice == "4":
            print("\n--Allow Cash Out--")
            print("1. Yes")
            print("2. No")
            option = input("Allow Cash Out? (1 for Yes / 2 for No): ")
            if option == "1":
                print(" Cash Out enabled.")
            else:
                print(" Cash Out disabled.")

        elif choice == "5":
            print("\n--Financial Services--")
            print("1. Loans")
            print("2. Savings")
            print("3. Insurance")
            service = input("Choose a service: ")
            print(f" You selected Financial Service option {service}.")

        elif choice == "#":
            print("\n--Next Page--")
            print("More services coming soon...")

        elif choice == "0":
            print("\nExiting Dictionary Menu... Goodbye!")
            break

        else:
            print("\n Invalid option. Please try again.")


# ----------------- SET VERSION -----------------
def momo_menu_set():
    # Keep asking until user enters the correct code
    user_code = input("Enter your money transfer code (*170#): ")
    while user_code != "*170#":
        print("Invalid code. Please try again.")
        user_code = input("Enter your money transfer code (*170#): ")

    print("\nCode accepted!")

    # Store menu options in a set
    main_menu_set = {
        "1. Transfer Money",
        "2. MoMoPay & PayBill",
        "3. Airtime & Bundles",
        "4. Allow Cash Out",
        "5. Financial",
        "#. Next",
        "0. Cancel"
    }

    while True:
        print("\n--- Main Menu (Set) ---")
        for option in main_menu_set:
            print(option)

        choice = input("Select an option (just type the number/#/0): ")

        if choice == "1":
            print("\n--Transfer Money--")
            transfer_set = {
                "1. MoMo User",
                "2. Non MoMo User",
                "3. Send with Care",
                "4. Favorite",
                "5. Other Network",
                "6. Bank Account"
            }
            for sub in transfer_set:
                print(sub)

            receiver = input("Enter the receiver's MoMo number: ")
            amount = input("Enter the amount of money: ")
            pin = input("Enter the PIN code to confirm: ")
            print(f"\n You have successfully transferred {amount} to {receiver}.")
            print("Transaction complete.")

        elif choice == "2":
            print("\n--MoMoPay & PayBill--")
            print("1. Pay with MoMoPay")
            print("2. Pay Bill")
            biller = input("Enter the biller/merchant name: ")
            amount = input("Enter amount to pay: ")
            pin = input("Enter your PIN to confirm: ")
            print(f"\n Payment of {amount} to {biller} successful!")

        elif choice == "3":
            print("\n--Airtime & Bundles--")
            print("1. Buy Airtime")
            print("2. Buy Data Bundle")
            number = input("Enter phone number: ")
            amount = input("Enter amount: ")
            pin = input("Enter PIN to confirm: ")
            print(f"\n You have successfully recharged {number} with {amount}.")

        elif choice == "4":
            print("\n--Allow Cash Out--")
            print("1. Yes")
            print("2. No")
            option = input("Allow Cash Out? (1 for Yes / 2 for No): ")
            if option == "1":
                print(" Cash Out enabled.")
            else:
                print(" Cash Out disabled.")

        elif choice == "5":
            print("\n--Financial Services--")
            print("1. Loans")
            print("2. Savings")
            print("3. Insurance")
            service = input("Choose a service: ")
            print(f" You selected Financial Service option {service}.")

        elif choice == "#":
            print("\n--Next Page--")
            print("More services coming soon...")

        elif choice == "0":
            print("\nExiting Set Menu... Goodbye!")
            break

        else:
            print("\n Invalid option. Please try again.")


# ----------------- RUN BOTH -----------------
print("Which version do you want to try?")
print("1. Dictionary Menu")
print("2. Set Menu")

menu_choice = input("Enter 1 or 2: ")

if menu_choice == "1":
    momo_menu_dict()
elif menu_choice == "2":
    momo_menu_set()
else:
    print(" Invalid choice. Exiting...")
