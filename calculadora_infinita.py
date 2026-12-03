numero_1 = float(input("Digite um número: "))
numero_2 = float(input("Digite outro número: "))
operador = input("Qual será a operação: + ou - ou * ou /: ")

#lógica que vocês vão fazer
if operador == "+":
  resposta = numero_1+numero_2
if operador == "-":
  resposta = numero_1-numero_2
if operador == "*":
  resposta = numero_1*numero_2
if operador == "/":
  resposta = numero_1/numero_2
#------------------------

print(f"A resposta é {resposta}")
continua = input("Você quer fazer mais operações? sim/não").lower()
while continua == "sim":
  numero_1 = resposta
  numero_2 = float(input("Digite o próximo número: "))
  operador = input("Digite qual será a operação seguinte: ")
  if operador == "+":
    resposta = numero_1+numero_2
  elif operador == "-":
    resposta = numero_1-numero_2
  elif operador == "*":
    resposta = numero_1*numero_2
  elif operador == "/":
    resposta = numero_1/numero_2
  print(f"Novo resultado: {resposta}")
  continua = input("Ainda quer continuar: sim/não")
