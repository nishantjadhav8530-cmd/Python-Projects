print("=== Simple Calculator ===")

a = float(input("Pehla number: "))
b = float(input("Dusra number: "))

print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Option chuno (1-4): ")

if choice == "1":
    print("Answer =", a + b)
elif choice == "2":
    print("Answer =", a - b)
elif choice == "3":
    print("Answer =", a * b)
elif choice == "4":
    if b != 0:
        print("Answer =", a / b)
    else:
        print("0 se divide nahi kar sakte.")
else:
    print("Galat option!")