# Programa de interface do cliente para pedidos de camisetas

print("Bem-vindo à Fábrica de Camisetas do Gabriel dos Reis Andrade\n")

# Função que permite ao funcionário escolher o modelo da camiseta e retorna o valor unitário
def escolha_modelo():
    modelos = {
        "MCS": 1.80,
        "MLS": 2.10,
        "MCE": 2.90,
        "MLE": 3.20
    }

    while True:
        print("Entre com o modelo desejado:")
        print("MCS - Manga Curta Simples")
        print("MLS - Manga Longa Simples")
        print("MCE - Manga Curta Com Estampa")
        print("MLE - Manga Longa Com Estampa")
        modelo = input(">>").strip().upper()

        if modelo in modelos:
            return modelos[modelo]
        else:
            print("Escolha inválida, entre com o modelo novamente.\n")

# Função que recebe a quantidade de camisetas e aplica o desconto de acordo com a faixa
def num_camisetas():
    while True:
        try:
            qtd = int(input("Entre com o número de camisetas: "))
            if qtd > 20000:
                print("Não aceitamos tantas camisetas de uma vez.")
                print("Por favor, entre com o número de camisetas novamente.\n")
            elif qtd < 20:
                return qtd
            elif qtd < 200:
                return qtd * 0.95  # 5% desconto
            elif qtd < 2000:
                return qtd * 0.93  # 7% desconto
            else:
                return qtd * 0.88  # 12% desconto
        except ValueError:
            print("Valor inválido. Digite um número inteiro.\n")

# Função que pergunta o tipo de frete e retorna o valor correspondente
def frete():
    while True:
        print("\nEscolha o tipo de frete:")
        print("1 - Frete por transportadora - R$ 100.00")
        print("2 - Frete por Sedex - R$ 200.00")
        print("0 - Retirar pedido na fábrica - R$ 0.00")
        op = input(">>").strip()
        if op == "1":
            return 100.00
        elif op == "2":
            return 200.00
        elif op == "0":
            return 0.00
        else:
            print("Opção de frete inválida. Escolha novamente.\n")

# Bloco principal que integra todas as etapas e calcula o total da compra
try:
    preco_modelo = escolha_modelo()       # Seleciona modelo e valor unitário
    quantidade = num_camisetas()          # Recebe quantidade e aplica desconto
    frete_valor = frete()                 # Calcula valor do frete

    total = (preco_modelo * quantidade) + frete_valor  # Calcula o total

# Exibição do resumo da compra
    print(f"\nTotal: R$ {total:.2f} (Modelo: {preco_modelo:.2f} * Quantidade(com desconto): {quantidade:.0f} + frete: {frete_valor:.2f})")

# Tratamento de erro genérico para possíveis exceções imprevistas
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
