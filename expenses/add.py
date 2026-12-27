def add_expense():
    
    while True:
        name = input("enter expense name :")
        amount = float(input("enter money :"))
        category = input("enter category :")

        expense = {
            "name": name,
            "amount":amount,
            "category": category
        }
        with open("expenses.txt", "a") as file:
            file.write(
                f"{expense["name"]}|{expense["amount"]}|{expense["category"]}\n"
            )
        print("exepenses added succesfully")
        choice = input("\nAdd another exepense ?(yes/no)")

        if choice.lower() == "no":
            break
if __name__ == "__main__":
    add_expense()