nome=input("Qual seu nome?")
idade=int(input("Qual sua idade?"))
altura=float(input("Qual sua altura?(M): "))
peso=float(input("Qual seu peso?(KG): "))

if idade>=18:
    print("Maior de idade.")
else: 
    print("Menor de idade")

imc= peso/(altura**2)
print("Seu IMC é:", round(imc, 2))

if imc<=18.5:
    print("Abaixo do peso!")
elif imc<24.9:
    print("Peso normal!")
elif imc<29.9:
    print("Sobrepeso")
elif imc<34.9:
    print("Obesidade grau 1!")
elif imc<39.9:
    print("Obesidade grau 2!")
else:
    print("Obesidade grau 3!")



