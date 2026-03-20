def verificar_parenteses(expressao):
    pilha = []

    for char in expressao:
        if char == "(":
            pilha.append(char)
        elif char == ")":
            if not pilha:
                return "Inválido"
            pilha.pop()

    return "Válido" if not pilha else "Inválido"