fila = []
atendidos = 0

while True:
    print("\n1-Adicionar | 2-Chamar | 3-Desistir | 4-Mostrar | 5-Fechar")
    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Nome do cliente: ")
        if nome in fila:
            print("Aviso: Esse nome já está na fila!")
        else:
            fila.append(nome)
            print(f"{nome} entrou na fila.")

    elif opcao == "2":
        if len(fila) == 0:
            print("Aviso: Fila vazia!")
        else:
            chamado = fila.pop(0)
            atendidos = atendidos + 1
            print(f"Chamando: {chamado}!")

    elif opcao == "3":
        nome = input("Nome de quem desistiu: ")
        if nome in fila:
            fila.remove(nome)
            print(f"{nome} removido.")
        else:
            print("Aviso: Cliente não encontrado.")

    elif opcao == "4":
        if len(fila) == 0:
            print("Aviso: Fila vazia!")
        else:
            posicao = 1
            for cliente in fila:
                print(f"{posicao}º - {cliente}")
                posicao = posicao + 1

    elif opcao == "5":
        print("RESTAURANTE FECHADO")
        print(f"Clientes atendidos hoje: {atendidos}")
        print(f"Clientes que restaram na fila: {len(fila)}")
        if len(fila) > 0:
            print(f"Nomes de quem ficou sem atender: {fila}")
        break