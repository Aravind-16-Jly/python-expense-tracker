def total_expense():
    try:
        total = 0
        with open("expenses.txt","r")as file:
            lines = file.readlines()
            
        for line in lines:
            line = line.strip()
            details = line.split("|")

            amount = float(details[1])
            total += amount
        print(f"Total amount spent : ${total:.2f}")

    except FileNotFoundError:
        print("no money spent this month")

if __name__ == "__main__":
    total_expense()