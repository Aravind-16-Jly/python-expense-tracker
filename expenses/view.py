def view_expenses():
    try:
        with open("expenses.txt", "r",) as file:
            lines = file.readlines()

            if not lines:
                print("no expenses found")
                return
            
            for index, line in enumerate(lines, start=1):
                lines = line.strip()
                details = line.split("|")

                if len(details) != 3:
                    continue

                print(f"{index}.{details[0]} | ${details[1]} | {details[2]}")

    except FileNotFoundError :
        print("no expenses found")
    
if __name__ == "__main__":
    view_expenses()