''' Escreva um algoritmo em python que tenha a entrada de:
nome e salário bruto.'''

# INSS
nome = input("Digite seu nome: ").upper() #.upper() = deixar em caixa alta // .lower() deixar minusculo o texto
salarioBruto = float(input("Qual é o seu salário bruto: ").replace(',','.'))

if salarioBruto >= 3000:
    desc_inss = salarioBruto * 0.11
elif salarioBruto >= 2000:
    desc_inss = salarioBruto * 0.09
else:
    desc_inss = salarioBruto * 0.08

# Vale transporte!

if salarioBruto >= 2000:
    vale = salarioBruto * 0.06
else:
    vale = salarioBruto * 0.05

# Bônus:

if salarioBruto >= 3000:
    bonus =  300
else:
    bonus =  200

# Cargo:

if salarioBruto >= 300:
    cargo = "Acionista"
elif salarioBruto >= 2000:
    cargo = "Gerente"
else:
    cargo = "vendedor"

salarioLiquido = salarioBruto - (desc_inss + vale) + bonus
# salarioLiquido = salarioBruto - inss - vale + bonus

# Saídas:

print(f"Nome: {nome}")
print(f"Salário: {salarioBruto: .2f}".replace('.',','))
print(f"Inss: {desc_inss: .2f}".replace('.',','))
print(f"Vale:  {vale: .2f}".replace('.',','))
print(f"Bônus:  {bonus: .2f}".replace('.',','))
print(f"Cargo:  {cargo}")
print(f"Salário:  {salarioLiquido: .2f}".replace('.',','))