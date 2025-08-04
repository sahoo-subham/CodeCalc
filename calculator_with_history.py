
def show_history():
    file = open("history.txt","r")
    lines = file.read()
    if len(lines) == 0:
        print("No history found!")
    else:
        print(lines)
    file.close()

def clear_history():
    file = open("history.txt","w")
    file.close()
    print("Cleared history!")

def save_to_history(equation,result):
    with open("history.txt","a") as file:
        file.write(equation + " = " + str(result) + "\n")

def calculate(user_input):
    parts = user_input.split()

    if len(parts) != 3:
        print("Invalid input. Use format:<number> <operator> <number> (e.g 8 + 3 ) ")
        return

    num1 = float(parts[0])
    opr = parts[1]
    num2 = float(parts[2])

    if opr == "+":
        result = num1 + num2
    elif opr == "-":
        result = num1 - num2
    elif opr == "*":
        result = num1 * num2
    elif opr == "/":
        try:
            result = num1 / num2
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
            return
    elif opr == "%":
        result = num1 % num2
    else:
        print("Invalid operator. USE ONLY + - * / %.")
        return

    if int(result) == result:
        result = int(result)
    print("Result:",result)
    save_to_history(user_input,result)

def main():
    print("-----------------SIMPLE CALCULATOR (type history,clear or exit)------------------\n")
    while True:
        user_input = input("Enter calculation(+ - * / %) or command(history, clear or exit):\t")
        if user_input == "exit":
            print("Goodbye 🙋‍♂️")
            break
        elif user_input == "history":
            show_history()
        elif user_input == "clear":
            clear_history()
        else:
            calculate(user_input)

main()
