# Aula - UC Programação de Aplicativos

#Mensagem de boas-vindas
print("=== Meu Primeiro Programa ===")

#Variável com uma mensagem
mensagem = "olá mundo!"
numero = 10
print(mensagem,numero)

# Solicitando o nome do usuário
nome = input("digite o seu nome: ")

# Exibindo saudação personalizada
print("Bem-vindo(a),", nome, "!\n\n  barra n para soltar uma linha \n") 
print("Você acabou de escrever seu primeiro programa pyton!")

#calculadora simples 
print("\n--- Calculadora Básica ---")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2


print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")




#Soliciando o  idade do usuário
idade = input("Digite a sua idade: ")

#Solicitando o cpf do usuário
cpf = int(input("Digite seu cpf"))

#Soliciando a cidade do usuário
cidade = input("Digite a sua cidade: ")

#Soliciando o serviço do usuário
curso= input("Digite o seu servico: ")

nome = input("Seu nome: ")
idade = int(input("Sua idade: "))




print(f"Olá, {nome}!\n")
print(f"Você tem {idade} anos.\n")
print(f"Em 15 anos, você terá {idade + 15}.\n")


#loop finito 1 até 5
contador = 1
while contador <= 5:
    print(f"Contagem: {contador}")
    contador+= 1
print("Fim do loop!")
#loop infinito

while True:
    senha = input("Digite a senha")
    if senha == "python123":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")   

while True:
     print("\n=====MENU=====")
     print("Digite 1 para somar 2 números\n"
     "Digite 2 para verificar se o número é par\n"
     "Digite 0 para sair do loop"
     )
     escolha = int(input("Escolha uma opção: "))




