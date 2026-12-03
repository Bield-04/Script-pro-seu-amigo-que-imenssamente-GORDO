print("Vamos calcular o quão imensamente gordo você é!")
print("usando o IMC (Índice de Massa Corporal) para determinar o seu nível de gordura corporal.")

peso = float(input("Digite o seu peso em kg: "))
altura = float(input("Digite a sua altura em metros: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    print("Você está abaixo do peso ideal. Seu IMC é:", imc)

elif 18.5 <= imc < 24.9:
    print("Você está com o peso ideal. Seu IMC é:", imc)

elif 25 <= imc < 29.9:
    print("Você está acima do peso ideal. Seu IMC é:", imc)

elif 30 <= imc < 34.9:
    print("Você está com obesidade grau I. Seu IMC é:", imc)

elif 35 <= imc < 39.9:
    print("Você está com obesidade grau II. Seu IMC é:", imc)

else:
    print("Você está com obesidade grau III (mórbida). Seu IMC é:", imc)
