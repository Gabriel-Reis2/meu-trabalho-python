print("Olá, seja bem-vindo! Meu nome é Gabriel dos Reis.")

# Entrada do valor do pedido e quantidade de parcelas
valorDoPedido = float(input("Digite o valor do pedido: "))
quantidadeParcelas = int(input("Digite a quantidade de parcelas desejada: "))

# Inicializa o juros com 0 (caso caia na condição de 0% de juros)
juros = 0

# Determina o percentual de juros conforme a quantidade de parcelas
if quantidadeParcelas < 4:
    juros = 0  # Juros 0% para até 3 parcelas
elif quantidadeParcelas >= 4 and quantidadeParcelas < 6:
    juros = 4  # Juros 4% para 4 ou 5 parcelas
elif quantidadeParcelas >= 6 and quantidadeParcelas < 9:
    juros = 8  # Juros 8% para 6 a 8 parcelas
elif quantidadeParcelas >= 9 and quantidadeParcelas < 13:
    juros = 16  # Juros 16% para 9 a 12 parcelas
else:
    juros = 32  # Juros 32% para 13 parcelas ou mais

# Calcula o valor total com juros
valorTotalParcelado = valorDoPedido * (1 + juros / 100)

# Calcula o valor de cada parcela
valorDaParcela = valorTotalParcelado / quantidadeParcelas

# Mostra os resultados
print(f"Valor da parcela: R${valorDaParcela:.2f}")
print(f"Valor total parcelado: R${valorTotalParcelado:.2f}")