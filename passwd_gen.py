import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


def make_password():
    while True:
        try:
            nr_letters = int(input("How many letters would you like in your password?\n"))
            break
        except ValueError:
            print("Please only type a number.")

    while True:
        try:
            nr_symbols = int(input(f"How many symbols would you like in your password?\n"))
            break
        except ValueError:
            print("Please only type a number.")

    while True:
        try:
            nr_numbers = int(input(f"How many numbers would you like in your password?\n"))
            break
        except ValueError:
            print("Please only type a number.")


    passwd = ""

    for char in range(nr_letters):
        passwd += random.choice(letters)

    for char in range(nr_symbols):
        passwd += random.choice(symbols)

    for char in range(nr_numbers):
        passwd += random.choice(numbers)

    passwd = list(passwd)
    random.shuffle(passwd)
    mx_passwd = "".join(passwd)

    print(f"Your password is {mx_passwd}")
    return mx_passwd

