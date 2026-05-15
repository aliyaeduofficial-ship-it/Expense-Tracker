expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = input("Enter amount: ")

        expense = name + " - " + amount
        expenses.append(expense)

        file = open("expenses.txt", "a")
        file.write(expense + "\n")
        file.close()

        print("Expense Added!")

    elif choice == "2":
        file = open("expenses.txt", "r")
        print(file.read())
        file.close()

    elif choice == "3":
        print("Goodbye!")
        break