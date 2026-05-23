# Programa de interface do cliente para retirada do produto

print("----Bem-vindo a Loja de Marmitas do Gabriel dos Reis Andrade----")
print("------------------------Cardápio--------------------------------")
print("----------------------------------------------------------------")
print("---| Tamanho  |  Bife Acebolado(BA)  |  Filé de Frango(FF)  |---")
print("---|    P     |       R$ 16.00       |       R$ 15.00       |---")
print("---|    M     |       R$ 18.00       |       R$ 17.00       |---")
print("---|    G     |       R$ 22.00       |       R$ 21.00       |---")
print("----------------------------------------------------------------")


total = 0

# Loop principal 
while True:
    # Input do sabor
    sabor = input("Digite o sabor desejado (BA/FF): ").upper()

    # Verifica sabor válido
    if sabor != "BA" and sabor != "FF":
        print("Sabor inválido. Tente novamente") 
        print() 
        continue 

    # Input do tamanho
    tamanho = input("Digite o tamanho desejado (P/M/G): ").upper()

    # Verifica tamanho válido
    if tamanho != "P" and tamanho != "M" and tamanho != "G":
        print("Tamanho inválido. Tente novamente") 
        print() 
        continue 

    # Modelo para calcular o preço
    if sabor == "BA":
        if tamanho == "P":
            preco = 16
        elif tamanho == "M":
            preco = 18
        else:  # G
            preco = 22

    elif sabor == "FF":
        if tamanho == "P":
            preco = 15
        elif tamanho == "M":
            preco = 17
        else:  # G
            preco = 21

    print(f"Você escolheu: {sabor} - Tamanho: {tamanho} - Preço: R$ {preco:.2f}")
    print()
    # Soma ao total
    total += preco

    # Pergunta se deseja mais alguma coisa
    mais = input("Deseja pedir mais alguma coisa? (S/N): ").upper()
    print()

    if mais == "S":
        continue  # Volta ao início do while
    else:
        break

# Mostra o total final
print(f"O total do seu pedido foi: R$ {total:.2f}")
