def conceito(nota0):
    if nota >=9:
        conceito = "A"
    elif nota >=7:
        conceito = "B"
    elif nota >= 5:
        conceito = "C"
    else:
        conceito = "D"

    return conceito

nota = float(input("Digite a nota do aluno: "))
print("Conceito:", conceito(nota))