# 1 - Calculadora Básica
print("===== CALCULADORA BÁSICA =====")
num1 = float(input("Digite o primeiro número: "))
operacao = input("Escolha a operação (+, -, *, /): ")
num2 = float(input("Digite o segundo número: "))

if operacao == "+":
    resultado = num1 + num2
elif operacao == "-":
    resultado = num1 - num2
elif operacao == "*":
    resultado = num1 * num2
elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
    else:
        resultado = "Erro! Divisão por zero."
else:
    resultado = "Operação inválida."

print(f"Resultado: {resultado}\n")


# 2 - Média da Turma
print("===== MÉDIA DA TURMA =====")
quantidade = int(input("Quantos alunos há na turma? "))
soma_notas = 0

for i in range(1, quantidade + 1):
    nota = float(input(f"Digite a nota do aluno {i}: "))
    soma_notas += nota

media_turma = soma_notas / quantidade
print(f"A média da turma é: {media_turma:.2f}\n")


# 3 - Verificador de Senha Segura
print("===== VERIFICADOR DE SENHA =====")
senha = input("Digite uma senha: ")

tem_numero = any(char.isdigit() for char in senha)
comprimento_valido = len(senha) >= 8

if comprimento_valido and tem_numero:
    print("Senha válida! Atende aos critérios de segurança.\n")
else:
    print("Senha inválida! A senha deve ter pelo menos 8 caracteres e conter ao menos um número.\n")


# 4 - Classificador de Números Pares e Ímpares
print("===== CLASSIFICADOR DE NÚMEROS =====")
pares = 0
impares = 0

while True:
    numero = input("Digite um número (ou 'sair' para encerrar): ")
    if numero.lower() == "sair":
        break
    try:
        numero = int(numero)
        if numero % 2 == 0:
            pares += 1
            print(f"{numero} é PAR.")
        else:
            impares += 1
            print(f"{numero} é ÍMPAR.")
    except ValueError:
        print("Por favor, digite um número válido.")

print(f"\nTotal de números pares: {pares}")
print(f"Total de números ímpares: {impares}")
