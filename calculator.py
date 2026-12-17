number_1 = input("Podaj liczbę pierwszą: ")
number_2 = input("Podaj liczbę drugą: ")

operation = input("Podaj operację (+, -, *, /): ")

if operation == "+":
    print(number_1 + number_2)
elif operation == "-":
    print(number_1 - number_2)
else:
    print("Nieprawidłowa operacja")