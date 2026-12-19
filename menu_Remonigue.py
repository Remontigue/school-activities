def print_menu():
    while True:
        print("\n==========================================")
        print("         TOPIC 1: PRINT STATEMENTS        ")
        print("==========================================")
        print("1. Basic Print & Escape Characters (\\n, \\t)")
        print("2. String Formatting & Text Box")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            print("\n--- EXPLANATION ---")
            print("print() displays output. \\n adds a new line, \\t adds a tab.")
            print("\n--- OUTPUT ---")
            print("Welcome to ITCS102!\n\tSchool: DLL\n\tCourse: BSIT")
            input("\nPress Enter to continue...")
        elif choice == "2":
            print("\n--- EXPLANATION ---")
            print("Combining text and variables using f-strings.")
            nick = input("Enter your nickname -----> ")
            print("\n--- OUTPUT ---")
            print("******************************")
            print(f"*\tHELLO, {nick.upper()}!\t*")
            print("******************************")
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")

def variables_menu():
    while True:
        print("\n==========================================")
        print("            TOPIC 2: VARIABLES            ")
        print("==========================================")
        print("1. Basic Data Types (str, int, float, bool)")
        print("2. Swapping Two Variable Values")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            print("\n--- EXPLANATION ---")
            print("Variables store different types of data.")
            student_name = "Remontigue"
            year_level = 1
            gwa = 1.50
            is_enrolled = True
            print("\n--- OUTPUT ---")
            print("String:", student_name, "| Int:", year_level, "| Float:", gwa, "| Bool:", is_enrolled)
            input("\nPress Enter to continue...")
        elif choice == "2":
            print("\n--- EXPLANATION ---")
            print("Swapping values of two variables using a temporary variable.")
            a = input("Enter value for A -----> ")
            b = input("Enter value for B -----> ")
            temp = a
            a = b
            b = temp
            print("\n--- OUTPUT ---")
            print("After swapping -> A =", a, "| B =", b)
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")

def operators_menu():
    while True:
        print("\n==========================================")
        print("            TOPIC 3: OPERATORS            ")
        print("==========================================")
        print("1. Arithmetic Operators (+, -, *, /, //, %)")
        print("2. Comparison Operators (==, !=, >, <)")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            print("\n--- EXPLANATION ---")
            print("Arithmetic operators perform math calculations.")
            try:
                x = int(input("Enter first whole number -----> "))
                y = int(input("Enter second whole number -----> "))
                print("\n--- OUTPUT ---")
                print("Addition (+):", x + y)
                print("Subtraction (-):", x - y)
                print("Multiplication (*):", x * y)
                if y != 0:
                    print("Division (/):", x / y)
                    print("Floor Division (//):", x // y)
                    print("Modulus (%):", x % y)
                else:
                    print("Cannot divide by zero!")
            except ValueError:
                print("Error: Please enter whole numbers only.")
            input("\nPress Enter to continue...")
        elif choice == "2":
            print("\n--- EXPLANATION ---")
            print("Comparison operators return True or False.")
            try:
                num1 = int(input("Enter number 1 -----> "))
                num2 = int(input("Enter number 2 -----> "))
                print("\n--- OUTPUT ---")
                print(num1, "==", num2, "->", num1 == num2)
                print(num1, "!=", num2, "->", num1 != num2)
                print(num1, ">", num2, "->", num1 > num2)
                print(num1, "<", num2, "->", num1 < num2)
            except ValueError:
                print("Error: Please enter whole numbers only.")
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")

def conditionals_menu():
    while True:
        print("\n==========================================")
        print("          TOPIC 4: CONDITIONALS           ")
        print("==========================================")
        print("1. Grade Remarks Checker (if-elif-else)")
        print("2. Odd or Even Number Checker")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            print("\n--- EXPLANATION ---")
            print("if-elif-else checks conditions in order.")
            try:
                grade = float(input("Enter grade (0-100) -----> "))
                print("\n--- OUTPUT ---")
                if 90 <= grade <= 100:
                    print("Remarks: Excellent!")
                elif 80 <= grade < 90:
                    print("Remarks: Very Good!")
                elif 75 <= grade < 80:
                    print("Remarks: Passed!")
                elif 0 <= grade < 75:
                    print("Remarks: Failed.")
                else:
                    print("Invalid grade! Enter 0 to 100 only.")
            except ValueError:
                print("Error: Please enter a valid number.")
            input("\nPress Enter to continue...")
        elif choice == "2":
            print("\n--- EXPLANATION ---")
            print("Modulus (% 2) checks if a number is divisible by 2.")
            try:
                num = int(input("Enter a whole number -----> "))
                print("\n--- OUTPUT ---")
                print(num, "is an EVEN number." if num % 2 == 0 else "is an ODD number.")
            except ValueError:
                print("Error: Please enter a whole number.")
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")
def loops_menu():
    while True:
        print("\n==========================================")
        print("              TOPIC 5: LOOPS              ")
        print("==========================================")
        print("1. For Loop: Multiplication Table")
        print("2. While Loop: Countdown Timer")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            print("\n--- EXPLANATION ---")
            print("for loop repeats code a fixed number of times.")
            try:
                num = int(input("Enter a number -----> "))
                print("\n--- OUTPUT ---")
                for i in range(1, 11):
                    print(num, "x", i, "=", num * i)
            except ValueError:
                print("Error: Please enter a whole number.")
            input("\nPress Enter to continue...")
        elif choice == "2":
            print("\n--- EXPLANATION ---")
            print("while loop repeats while a condition is True.")
            try:
                count = int(input("Start countdown from -----> "))
                if count > 0:
                    print("\n--- OUTPUT ---")
                    while count > 0:
                        print(count)
                        count -= 1
                    print("Time is up!")
                else:
                    print("Enter a number greater than 0.")
            except ValueError:
                print("Error: Please enter a whole number.")
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")

def lists_menu():
    subjects = ["ITCS101", "ITCS102", "MATH101"]
    while True:
        print("\n==========================================")
        print("              TOPIC 6: LISTS              ")
        print("==========================================")
        print("Current List:", subjects)
        print("1. Add Item (append) | 2. Remove Item (remove) | 3. View Index | 0. Back")
        choice = input("Choose an option -----> ")
        if choice == "1":
            item = input("Enter subject code to add -----> ").upper()
            if item != "":
                subjects.append(item)
                print("Added! Updated List:", subjects)
            input("\nPress Enter to continue...")
        elif choice == "2":
            item = input("Enter subject code to remove -----> ").upper()
            if item in subjects:
                subjects.remove(item)
                print("Removed! Updated List:", subjects)
            else:
                print(item, "not found in list.")
            input("\nPress Enter to continue...")
        elif choice == "3":
            for i in range(len(subjects)):
                print("Index", i, "--->", subjects[i])
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0 to 3 only.")

def functions_menu():
    def compute_area(length, width):
        return length * width

    def greet_user(uname):
        print("Hello,", uname + "! Welcome to Functions in Python.")

    while True:
        print("\n==========================================")
        print("            TOPIC 7: FUNCTIONS            ")
        print("==========================================")
        print("1. Function with Parameter (Greeting)")
        print("2. Function with Return Value (Rectangle Area)")
        print("0. Back to Main Menu")
        choice = input("Choose an option -----> ")
        if choice == "1":
            name = input("Enter your name -----> ")
            greet_user(name)
            input("\nPress Enter to continue...")
        elif choice == "2":
            try:
                l = float(input("Enter length -----> "))
                w = float(input("Enter width -----> "))
                print("Area of Rectangle:", compute_area(l, w))
            except ValueError:
                print("Error: Please enter valid numbers.")
            input("\nPress Enter to continue...")
        elif choice == "0":
            break
        else:
            print("Invalid input! Please enter 0, 1, or 2 only.")
def user_defined_program():
    print("\n==========================================")
    print("       RUN USER-DEFINED PROGRAM           ")
    print("==========================================")
    print("Type your Python code line by line.")
    print("Type RUN on a new line to execute, or BACK to return.")
    lines = []
    while True:
        code_line = input(">>> ")
        if code_line == "RUN":
            break
        elif code_line == "BACK":
            return
        lines.append(code_line)
    print("\n--- USER PROGRAM OUTPUT ---")
    try:
        exec("\n".join(lines))
    except Exception as e:
        print("Python Error in your code:", e)
    print("---------------------------")
    input("\nPress Enter to continue...")

def user_guide():
    print("\n==========================================")
    print("       DOCUMENTATION & USER GUIDE         ")
    print("==========================================")
    print("1. Enter 0-9 to navigate menus; enter 0 inside submenus to go back.")
    print("2. Options 1-7 show explanations and demos for Python fundamentals.")
    print("3. Option 8 lets you write and run your own Python code (type RUN to execute).")
    print("==========================================")
    input("\nPress Enter to return to Main Menu...")

print("==========================================")
print("   DALUBHASAAN NG LUNGSOD NG LUCENA       ")
print("   ITCS102: PYTHON INTERACTIVE MENU       ")
print("==========================================")

user_name = input("What's your name? -----> ")
print("Hello,", user_name + "!")

start_program = False
while True:
    start_choice = input("Do you want to start your program? (yes/no) -----> ").strip().lower()
    if start_choice == "yes":
        start_program = True
        break
    elif start_choice == "no":
        print("Program did not start. Goodbye,", user_name + "!")
        break
    else:
        print("Invalid input! Please type yes or no only.")

while start_program:
    print("\n==========================================")
    print("   DALUBHASAAN NG LUNGSOD NG LUCENA       ")
    print("   ITCS102: PYTHON INTERACTIVE MENU       ")
    print("==========================================")
    print("1. Print Statements\n2. Variables\n3. Operators\n4. Conditionals")
    print("5. Loops\n6. Lists\n7. Functions\n8. Run User-Defined Program")
    print("9. Documentation / User Guide\n0. Exit")
    print("==========================================")
    main_choice = input("Select an option (0-9) -----> ")
    if main_choice == "1":
        print_menu()
    elif main_choice == "2":
        variables_menu()
    elif main_choice == "3":
        operators_menu()
    elif main_choice == "4":
        conditionals_menu()
    elif main_choice == "5":
        loops_menu()
    elif main_choice == "6":
        lists_menu()
    elif main_choice == "7":
        functions_menu()
    elif main_choice == "8":
        user_defined_program()
    elif main_choice == "9":
        user_guide()
    elif main_choice == "0":
        print("\nExiting program... Thank you,", user_name + "!")
        break
    else:
        print("Invalid choice! Please select from 0 to 9 only.")
