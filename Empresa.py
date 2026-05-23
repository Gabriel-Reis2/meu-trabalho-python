# Programa de cadastro de funcionários

print("Bem-vindo à Empresa do Gabriel dos Reis Andrade")

# Lista para armazenar os funcionários cadastrados
lista_funcionarios = []

# Variável que controla o ID único de cada funcionário, começa com o meu RU
id_global = 5321849

# Função para cadastrar um novo funcionário
def cadastrar_funcionario(id):
    print("--------------------------------------------------")
    print("---------- MENU CADASTRAR FUNCIONÁRIO ------------------")
    print(f"Id do Funcionário: {id}")

    # Solicita os dados do funcionário
    nome = input("Por favor entre com o nome do Funcionário: ")
    setor = input("Por favor entre com o setor do Funcionário: ")
    salario = float(input("Por favor entre com o salário do Funcionário: "))

    # Cria um dicionário com os dados do funcionário
    funcionario = {
        "id": id,
        "nome": nome,
        "setor": setor,
        "salario": salario
    }

    # Adiciona uma cópia do dicionário à lista de funcionários
    lista_funcionarios.append(funcionario.copy())
    print("--------------------------------------------------")

# Função para consultar funcionários cadastrados
def consultar_funcionarios():
    while True:
        print("--------------------------------------------------")
        print("---------- MENU CONSULTAR FUNCIONÁRIO ------------------")
        print("Escolha a opção desejada:")
        print("1 - Consultar Todos os Funcionários")
        print("2 - Consultar Funcionário por id")
        print("3 - Consultar Funcionário(s) por setor")
        print("4 - Retornar")
        opcao = input(">>")

        # Consulta todos os funcionários cadastrados
        if opcao == "1":
            print("----------------")
            for func in lista_funcionarios:
                print(f"id: {func['id']}")
                print(f"nome: {func['nome']}")
                print(f"setor: {func['setor']}")
                print(f"salário: {func['salario']}")
                print()
            print("----------------")

        # Consulta um funcionário específico pelo ID
        elif opcao == "2":
            id_busca = int(input("Digite o id do funcionário: "))
            encontrado = False
            for func in lista_funcionarios:
                if func['id'] == id_busca:
                    print("----------------")
                    print(f"id: {func['id']}")
                    print(f"nome: {func['nome']}")
                    print(f"setor: {func['setor']}")
                    print(f"salario: {func['salario']}")
                    print("----------------")
                    encontrado = True
            if not encontrado:
                print("Id não encontrado.")

        # Consulta todos os funcionários de um determinado setor
        elif opcao == "3":
            setor_busca = input("Digite o setor do(s) funcionário(s): ")
            encontrado = False
            print("----------------")
            for func in lista_funcionarios:
                if func['setor'].lower() == setor_busca.lower():
                    print(f"id: {func['id']}")
                    print(f"nome: {func['nome']}")
                    print(f"setor: {func['setor']}")
                    print(f"salario: {func['salario']}")
                    print()
                    encontrado = True
            if not encontrado:
                print("Nenhum funcionário encontrado nesse setor.")
            print("----------------")

        # Retorna ao menu principal
        elif opcao == "4":
            return

        # Caso o usuário digite uma opção inválida
        else:
            print("Opção inválida")

# Função para remover um funcionário pelo ID
def remover_funcionario():
    while True:
        print("--------------------------------------------------")
        print("------------ MENU REMOVER FUNCIONÁRIO ------------------")
        try:
            id_remover = int(input("Digite o id do funcionario a ser removido: "))
            for i, func in enumerate(lista_funcionarios):
                if func['id'] == id_remover:
                    lista_funcionarios.pop(i)
                    print("Funcionário removido com sucesso!")
                    return
            print("Id inválido")
        except ValueError:
            print("Por favor, insira um número válido.")

# Estrutura principal do programa com o menu principal
while True:
    print("--------------------------------------------------")
    print("--------------- MENU PRINCIPAL -------------------")
    print("Escolha a opção desejada:")
    print("1 - Cadastrar Funcionários")
    print("2 - Consultar Funcionário(s)")
    print("3 - Remover Funcionário")
    print("4 - Sair")
    opcao = input(">>")

    # Cadastra um novo funcionário e incrementa o ID
    if opcao == "1":
        cadastrar_funcionario(id_global)
        id_global += 1

    # Abre o menu de consulta
    elif opcao == "2":
        consultar_funcionarios()

    # Abre o menu para remover um funcionário
    elif opcao == "3":
        remover_funcionario()

    # Encerra o programa
    elif opcao == "4":
        print("Programa encerrado.")
        break

    # Caso o usuário digite uma opção inválida
    else:
        print("Opção inválida")
# Fim do programa
print("Obrigado por usar o sistema de cadastro de funcionários!")
