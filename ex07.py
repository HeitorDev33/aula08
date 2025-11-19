#tipo simplificado
def maiornum(a, b, c,):
    if a >= c and a >= b:
        return a
    elif b >= c and b >= a:
        return b
    else:
        return c

#tipo 2
'''
def maiornum(num1, num2, num3):
    if num1 > num2:
        print("O primeiro é maior")
    elif num2 > num3:
        print("O segundo é maior")
    else:
        print("O terceiro é maior")
    return num1, num2, num3
'''
a = int(input("Digite o 1º numero:"))
b = int(input("Digite o 2º numero:"))
c = int(input("Digite o 3º numero:"))
#print(maiornum(num1, num2, num3))
maior = maiornum(a, b, c,)

print(f"O numero maior é {maior}  ")