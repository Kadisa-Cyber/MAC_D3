print("\n Se digitar 0 para! \n")

maior = 0

while True:

    n = int(input("Digite um número: \n"))
    if n == 0:
        break
    if n > maior:
        maior = n
   
print(f"O maior número é: {maior}.")