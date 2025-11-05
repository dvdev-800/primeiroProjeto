numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

print(" + soma")
print(" - subtração")
print(" * multiplicação")
print(" / divisão")

op = input("Escolha uma operação: ")

match op:
    case "+":
      soma = numero1 + numero2
       print(f"{numero1} + {numero2} = {soma}")
     #print(f"{numero1 + numero2}") <--- outra forma de fazer
    case "-":
     soma = numero1 - numero2
        print(f"{numero1} - {numero2} = {sub}")
     #print(f"{numero1 - numero2}") <--- outra forma de fazer
    case "*":
     soma = numero1 * numero2
        print(f"{numero1} * {numero2} = {multiplicação}")
     #print(f"{numero1 * numero2}") <--- outra forma de fazer
    case "/":
     soma = numero1 / numero2
        print(f"{numero1} / {numero2} = {divisão}")
     #print(f"{numero1 / numero2}") <--- outra forma de fazer
