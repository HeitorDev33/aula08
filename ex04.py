def verifparimpar(numero):
    if numero % 2 == 0:
        print("Par")
    else:
        print("Impar")
    return numero

numero = float(input("Digite um numero:"))
print(verifparimpar(numero))