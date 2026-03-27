def eq2grau():
    a = float(input("Digite o A: \n"))
    b = float(input("Digite o B: \n"))
    c = float(input("Digite o C: \n"))

    if a == 0:
        print("Não é uma equação de segundo grau!")
    else:
        delta = (b*b) - (4*a*c) > 0
        if delta < 0:
            print("Não há raizes reais")
        else:
            x1 = (-(b) + (delta**0.5))/(2*a)
            x2 = (-(b) - (delta**0.5))/(2*a)
            print(f"As raizes são: {x1} e {x2}")

    


opc = 1
while True:
    eq2grau()

    opc = int(input("Você deseja sair? Digite 0, se não digite outro numero"))
    if opc == 0:
        break