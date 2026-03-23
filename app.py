print("CALCULADORA DE CONSUMO ELÉTRICO INTELIGÊNTE")

# ENTRADA
aparelho = input("Qual o tipo de aparelho? ")
potencia = float(input("Qual a potência do aparelho em watts (W)? "))
horasDia = float(input("Qual o tempo médio de uso diário em horas? "))

# PROCESSAMENTO
consumoMensal = (potencia * horasDia * 30) / 1000
custo_estimado = (consumoMensal * 0.75)

# SAÍDA
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumoMensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_estimado:.2f}")