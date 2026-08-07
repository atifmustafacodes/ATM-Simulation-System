# ==========================
# ATM Simulation System
# ==========================

# Dictionary to store clients
accounts = {}


# --------------------------
# Add Client Function
# --------------------------

def add_client():

    account = input("Enter Account Number: ")

    if account in accounts:
        print("Account Already Exists!")

    else:

        name = input("Enter Client Name: ")
        pin = input("Enter PIN: ")
        balance = int(input("Enter Opening Balance: "))

        accounts[account] = {
            "name": name,
            "pin": pin,
            "balance": balance,
            "statement": []
        }

        print("Client Added Successfully!")


# --------------------------
# View Clients Function
# --------------------------

def view_clients():

    if len(accounts) == 0:

        print("No Clients Available!")

    else:

        print("\n====== Client List ======")

        for account in accounts:

            print("Account Number :", account)
            print("Client Name    :", accounts[account]["name"])
            print("Balance        :", accounts[account]["balance"])
            print("---------------------------")

# --------------------------
# Login Function
# --------------------------

def login():

    account = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if account in accounts:

        if accounts[account]["pin"] == pin:

            print("\nLogin Successful!")

            print("\n====== ATM MENU ======")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Logout")

            choice = input("Enter Your Choice: ")

            if choice == "1":

                print("Current Balance :", accounts[account]["balance"])

            elif choice == "2":

                amount = int(input("Enter Deposit Amount: "))

                accounts[account]["balance"] += amount

                print("Money Deposited Successfully!")

            elif choice == "3":

                amount = int(input("Enter Withdraw Amount: "))

                if amount <= accounts[account]["balance"]:

                    accounts[account]["balance"] -= amount

                    print("Money Withdrawn Successfully!")

                else:

                    print("Insufficient Balance!")

            elif choice == "4":

                print("Logged Out Successfully!")

            else:

                print("Invalid Choice!")

        else:

            print("Wrong PIN!")

    else:

        print("Account Not Found!")

# --------------------------
# Main Program
# --------------------------

while True:

    print("\n========== ATM SIMULATION SYSTEM ==========")
    print("1. Add Client")
    print("2. View Clients")
    print("3. Login")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        add_client()

    elif choice == "2":

        view_clients()

    elif choice == "3":

        login()

    elif choice == "4":

        print("\nThank You For Using ATM Simulation System!")
        break

    else:

        print("Invalid Choice! Please Try Again.")