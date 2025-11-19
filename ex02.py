def verif(media):
    if media >= 7:
        print("Aprovado ")
    elif media >= 5:
        print("Recuperação")
    else:
        print("Reprovado")
    return media

media = float(input("Digite sua nota: "))
print(verif(media))