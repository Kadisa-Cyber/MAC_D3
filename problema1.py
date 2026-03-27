a = int(input("Digite o número 1: \n"))
b = int(input("Digite o número 1: \n"))
c = int(input("Digite o número 1: \n"))

if a > b and a > c:
    print(f"O maior número é {a}!")
elif b > a and b > c:
    print(f"O maior número é {b}!")
else:
    print(f"O maior número é {c}!")