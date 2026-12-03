nome = input("Escreva seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))

imc = peso/(altura * altura)

cidade = input("Digite sua cidade: ")
carteira_de_motorista = input("Tem carteira do motorista: ").lower()
lista_de_respostas = ["sim", "possuo", "verdade", "tenho", "tem", "aham", "positivo", "claro", "ok", "okay"]

if lista_de_respostas.__contains__(carteira_de_motorista):
    carteira_de_motorista = True
else:
    carteira_de_motorista = False

print(f"nome: {nome}, idade: {idade}, altura: {altura}, peso: {peso}, imc = {imc}, cidade: {cidade}, tem carteira: {carteira_de_motorista}")

if imc < 18.5:
  print("Tá raquetiko!")
elif imc >= 18.5 and imc < 24.9:
  print("Você tá patrão")
elif imc > 25 and imc < 29.9:
  print("Super Obeso nível I")
elif imc > 30 and imc <34.9:
  print("Super Obeso nível II")
else:
  print("Super Obeso nível III")

#CHAVE : VALOR
#Chave indentifica
#Valor contém o valor da chave
pessoa = {
    "nome" : nome,
    "idade" : idade,
    "altura" : altura,
    "peso" : peso,
    "imc" : imc,
    "cidade" : cidade,
    "carteira_de_motorista" : carteira_de_motorista
}

for _, valor in pessoa.items():
    print(f"Valor: {valor}")