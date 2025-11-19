def verifnum(numero):
    if numero > 0:
        print("O número é positivo. ")
    elif numero < 0:
        print("O número é negativo. ")
    else:
        print("O numero é zero. ")
    
    return numero
        
numero = float(input("Digite um número: "))
print(verifnum(numero))