import os

while True:
    os.system("cls")

    print("0 : Soma")
    print("1 : Subtração")
    print("2 : Multiplicação")
    print("3 : Divisão")
    print("4 : Exponenciação")

    operacao = input("Escolha a operação que deseja realizar: ")

    if operacao not in ["0", "1", "2", "3", "4"]:
        print("Opção inválida, tente novamente.")
        input("\nPressione Enter para continuar...")
        continue

    num1 = float(input("Digite o primeiro número: "))
    num2= float(input("Digite o segundo número: "))

    if operacao == "0":
        soma = num1 + num2
        print(f"O resultado é: {soma}")
    elif operacao == "1":
        subtracao = num1 - num2
        print(f"O resultado é: {subtracao}")
    elif operacao == "2":
        multiplicação = num1 * num2
        print(f"O resultado é: {multiplicação}")
    elif operacao == "3":
        if num2 == 0:
            print("Erro: Não é possível dividir por zero.")
        else:
            resultado = num1 / num2
            print(f"O resultado é: {resultado}")
    elif operacao == "4":
        exponenciacao = num1 ** num2
        print(f"O resultado é: {exponenciacao}")

    pergunta = input("Deseja fazer outra operação? (s/n) ").lower()
    if pergunta != "s":
        break

print("\nObrigado por usar a calculadora!")