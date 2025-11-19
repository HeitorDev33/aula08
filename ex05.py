def classidae(idade):
    if idade < 13:
        print("Criança")
    elif idade < 18:
        print("Adolecente")
    elif idade < 60: 
        print("Adulto")
    else:
        print("Melhor idade")
    return idade

idade = int(input("Digite sua idade: "))
print(classidae(idade))