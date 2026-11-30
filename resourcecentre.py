# ============================================================
# Resource Centre System
# ============================================================

c = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
l = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count


def read_int(prompt):
    # keeps asking until the user types a whole number
    while True:
        value = input(prompt)
        try:
            return int(value)
        except ValueError:
            print("Please enter a number.")


def menu():
    x = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not 0 <= x <= 5:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        x = read_int("Enter your choice >")
        if not 0 <= x <= 5:
            print("Invalid choice, please enter again.\n")
    return x


def go():
    x = menu()
    while x != 0:

        if x == 1:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = read_int("Enter option to select item type >")
            if t == 1:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                c.append([tag, desc, "Yes", ""])
                print("Digital camera added.")
            elif t == 2:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                l.append([tag, desc, "Yes", ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif x == 2:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for i in c:
                if i[2] == "Yes":
                    print(i[0], i[1])
            for i in l:
                if i[2] == "Yes":
                    print(i[0], i[1])

        elif x == 3:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = read_int("Enter option to select item type >")
            if t == 1:
                for i in c:
                    if i[2] == "Yes":
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                d = input("Enter due date >")
                found = False
                for i in c:
                    if i[0] == tag and i[2] == "Yes":
                        i[2] = "No"
                        i[3] = d
                        found = True
                        print("Camera", tag, "loaned out.")
                if not found:
                    print("Invalid asset tag or camera not available.")
            elif t == 2:
                for i in l:
                    if i[2] == "Yes":
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                d = input("Enter due date >")
                found = False
                for i in l:
                    if i[0] == tag and i[2] == "Yes":
                        i[2] = "No"
                        i[3] = d
                        found = True
                        print("Laptop", tag, "loaned out.")
                if not found:
                    print("Invalid asset tag or laptop not available.")
            else:
                print("Invalid item type.")

        elif x == 4:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            t = read_int("Enter option to select item type >")
            if t == 1:
                tag = input("Enter asset tag >")
                found = False
                for i in c:
                    if i[0] == tag and i[2] == "No":
                        i[2] = "Yes"
                        i[3] = ""
                        found = True
                        print("Camera", tag, "returned.")
                if not found:
                    print("Invalid asset tag or camera not on loan.")
            elif t == 2:
                tag = input("Enter asset tag >")
                found = False
                for i in l:
                    if i[0] == tag and i[2] == "No":
                        i[2] = "Yes"
                        i[3] = ""
                        found = True
                        print("Laptop", tag, "returned.")
                if not found:
                    print("Invalid asset tag or laptop not on loan.")
            else:
                print("Invalid item type.")

        elif x == 5:
            print("")
            print("==============================================")
            print("Items available")
            print("==============================================")
            cams = count_available(c)
            laps = count_available(l)
            print("Digital cameras available:", cams)
            print("Laptops available:", laps)
            print("Total available:", cams + laps)

        else:
            print("Invalid choice.")

        x = menu()

    print("Good bye.")


def tag_unused():
    return "___never___"


go() 
