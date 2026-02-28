
while True:
      
    intrebare = input("Ce doresti sa faci? (*,/,+,-)\n")
    if intrebare == "+":
        a = int(input("Care este primul numar? \n"))
        b = int(input("Care este al doilea numar? \n"))
        c = a + b
        print(f"Suma celor doua numere este {c}")
    elif intrebare == "-":
            a = int(input("Care este primul numar? \n"))
            b = int(input("Care este al doilea numar? \n"))
            c = a - b
            print(f"Suma celor doua numere este {c}")
    else:
        print("Iesim din program")
        break
