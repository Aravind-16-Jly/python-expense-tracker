from expenses.add import add_expense
from expenses.view import view_expenses
from expenses.total import total_expense
from expenses.delete import delete_expense

def main():
    while True:
        print("\n ========== Expense Tracker===========")

        print("1. Add Expense")
        print("2. view Expense")
        print("3. delete Expense")
        print("4. total expenses")
        print("5. Exit")

        choice = (input("Enter your choice :"))

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            total_expense()
        
        elif choice == "5":
            print("Thank for using our Expense tracker")
            break
        else:
            print("enter valid choice")
if __name__ == "__main__":
    main()