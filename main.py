def main():
    while True:
        print("\n ========== Expense Tracker===========")

        print("1. Add Expense")
        print("2. view Expense")
        print("3. delete Expense")
        print("4. total expenses")
        print("5. Search expense")
        print("6. Exit")

        choice = (input("Enter your choice"))

        if choice == 1:
            print("Add expense")
        elif choice == 2:
            print("view expense")
        elif choice == 3:
            print("delete expense")
        elif choice == 4:
            print("total expense")
        elif choice == 5:
            print("search expense")
        elif choice == 6:
            print("Exit")
            break
        else:
            print("enter valid choice")

if __name__ == "__main__":
    main()