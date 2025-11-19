def preco_ingresso(idade):
    if idade < 12:
        return 10.00
    elif idade <= 18:
        return 15.00
    else:
        return 20.00

idade = int(input("Digite sua idade: "))
valor = preco_ingresso(idade)
print(f"O valor do ingresso é:{valor}")
