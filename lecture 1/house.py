name = input("Enter your name: ")

match name:
    case "harry" | "hermione" | "ron":
        print("Welcome to Hogwarts!")
    case "voldemort":
        print("You shall not pass!")
    case _:
        print("Hello,", name)        