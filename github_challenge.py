def add_expense():
    date = input("Enter the purchased date (DD-MM-YYYY): ")
    category = input("Enter the purchased category: ")
    amount = int(input("Enter the purchased amount: "))


    f=open("expenses.txt", "a")
    f.write(f"{date},{category},{amount}\n")

    print("Expense added successfully!\n")


def view_expense():
    print("\nAll Expenses:\n")
    try:
        f=open("expenses.txt", "r")
        for line in f:
            line = line.strip()
            if line:
                x = line.split(",")
                print(f"{x[0]} | {x[1]} = {x[2]}")

        print()
    except FileNotFoundError:
        print("No expenses found yet!\n")


def total_expense():
    total = 0
    try:
        f=open("expenses.txt", "r")
        for line in f:
            line = line.strip()
            if line:
                y = line.split(",")
                total += int(y[2])

        print("\nTotal expense:", total, "\n")
    except FileNotFoundError:
        print("No expenses found yet!\n")


while True:
    print(" ============= EXPENSE TRACKER =====================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Exit")
    print("-----------------------------------------------------")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expense()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1–4.\n")