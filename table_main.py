from table_class import Multiplicationtable

def main():
    start = input("Enter Your Number : ")
    end = input("Enter Your Number : ")

    if not start.isdigit() or not end.isdigit():
        print("Please enter a valid number")
        return

    if int(start) > int(end):
        print("Start number should be less than or equal to end number")
        return

    start = int(start)
    end = int(end)

    choice = input("Enter 1 to Overwrite or 2 to Append: ")

    if choice == "1":
        mode = "w"
    elif choice == "2":
        mode = "a"
    else:
        print("Invalid choice")
        return

    table = Multiplicationtable(start, end, mode)
    table.multiply()

    print("\nTables are saved in TXT, HTML AND CSV")


if __name__ == "__main__":
    main()
