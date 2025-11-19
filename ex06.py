def produto(desconto):
    if desconto >= 500:
        return desconto * 0.09
    elif desconto >= 200:
        return desconto * 0.08
    else:
        return desconto * 0.07
desconto = float(input("Valor do produto: "))
print(produto(desconto))