def inverter_string(palavra):
    pilha = []

    # Empilhar caracteres
    for char in palavra:
        pilha.append(char)

    # Desempilhar para inverter
    invertida = ""
    while pilha:
        invertida += pilha.pop()

    return invertida    