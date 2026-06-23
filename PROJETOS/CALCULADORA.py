import os

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" + "=" * 40)
    print("      CALCULADORA MATEMÁTICA")
    print("=" * 40)

    try:
        expressao = input("Digite a conta ")
        lista_numeros = []
        lista_operadores = []
        sacola_digitos = ""

        for caractere in expressao:
            if caractere.isdigit():
                sacola_digitos = sacola_digitos + caractere
            elif caractere in ['+', '-', '*', '/']:
                lista_numeros.append(float(sacola_digitos))
                lista_operadores.append(caractere)
                sacola_digitos = ""

        if sacola_digitos:
            lista_numeros.append(float(sacola_digitos))

        print("Lista de Números:", lista_numeros)
        print("Lista de Operadores:", lista_operadores)

        i = 0

        while i < len(lista_operadores):
            if lista_operadores[i] == '*' or lista_operadores[i] == '/':
                op = lista_operadores.pop(i)
                num1 = lista_numeros.pop(i)
                num2 = lista_numeros.pop(i)

                if op == '*':
                    resultado = num1 * num2
                elif op == '/':
                    resultado = num1 / num2
                lista_numeros.insert(i, resultado)
            else:
                i = i + 1

        while len(lista_operadores) > 0:
            op = lista_operadores.pop(0)
            num1 = lista_numeros.pop(0)
            num2 = lista_numeros.pop(0)

            if op == '+':
                resultado = num1 + num2
            elif op == '-':
                resultado = num1 - num2

            lista_numeros.insert(0, resultado)

        print("-" * 30)
        print("RESULTADO FINAL DA CONTA:", lista_numeros[0])
        print("-" * 30)

        opcao = input("\nDeseja fazer outra conta? (S/N): ")
        if opcao.upper() != 'S':
            print("\nObrigado por usar a calculadora! Até mais.")
            break

    except ZeroDivisionError:
        print("\n❌ Erro Matemático: Não é possível dividir por zero!")
        input("\nPressione Enter para continuar...")
        
    except Exception:
        print("\n❌ Erro de Sintaxe: Conta inválida!")
        input("\nPressione Enter para continuar...")