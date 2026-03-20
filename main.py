from inverter import inverter_string
from parenthesis import verificar_parenteses

def main():
    print("=== Inversão de String ===")
    palavra = input("Digite uma palavra: ")
    print("Resultado:", inverter_string(palavra))

    print("\n=== Verificação de Parênteses ===")
    expressao = input("Digite uma expressão: ")
    print("Resultado:", verificar_parenteses(expressao))


if __name__ == "__main__":
    main()