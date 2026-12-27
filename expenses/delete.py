def delete_expense():
    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

        if not lines:
            print("No expenses found!")
            return

        print("\n===== DELETE EXPENSE =====")

        for index, line in enumerate(lines, start=1):
            print(f"{index}. {line.strip()}")

        choice = int(input("\nEnter expense number to delete: "))

        if 1 <= choice <= len(lines):
            lines.pop(choice - 1)

            with open("expenses.txt", "w") as file:
                file.writelines(lines)

            print("Expense deleted successfully!")

        else:
            print("Invalid expense number!")

    except FileNotFoundError:
        print("Expense file not found!")

    except ValueError:
        print("Please enter a valid number!")


if __name__ == "__main__":
    delete_expense()