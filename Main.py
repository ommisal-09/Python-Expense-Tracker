expenseslist = []  # List to store expenses

print("Welcome to Expense Tracker!")

while True:
    print("\n==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice: "))

    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter Category (Food, Travel, Makeup, Books): ")
        description = input("Enter description: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenseslist.append(expense)
        print("\nExpense added successfully!")

    elif choice == 2:
        if len(expenseslist) == 0:
            print("No expenses added")
        else:
            print("\nAll Expenses:")
            count = 1

            for eachspend in expenseslist:
                print(f"Expense {count}")
                print(f"Date: {eachspend['date']}")
                print(f"Category: {eachspend['category']}")
                print(f"Description: {eachspend['description']}")
                print(f"Amount: ₹{eachspend['amount']}")
                print("--------------------")

                count += 1

    elif choice == 3:
        total = 0

        for eachspend in expenseslist:
            total = total + eachspend["amount"]

        print(f"Total Expense: ₹{total}")

    elif choice == 4:
        print("Thank you, visit again!")
        break

    else:
        print("Invalid Choice, Try Again")
