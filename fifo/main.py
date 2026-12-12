import os

LIMITE = 6
pessoas_fila = 0
pessoas_fila_prioritaria = 0
fila = [None] * LIMITE
fila_prioritaria = [None] * LIMITE
 


while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Bem vindo ao Mac! Nosso limite na fila é de {LIMITE} pessoas.")
    escolha = int(input("Escolha uma opção abaixo: \n 1 - Atender próximo da fila \n 2 - Cadastrar cliente \n 3 - Mostrar Fila \n 0 - Sair \n Opção: "))

    match escolha:
        case 1:
            if pessoas_fila_prioritaria > 0:
                print(f"{fila_prioritaria[0]} está sendo atendido da fila prioritária!")
                for indice in range(1, pessoas_fila_prioritaria):
                    fila_prioritaria[indice-1] = fila_prioritaria[indice]
                pessoas_fila_prioritaria -= 1
                fila_prioritaria[pessoas_fila_prioritaria] = None
            elif pessoas_fila > 0:
                print(f"{fila[0]} Está sendo atendido!")
                for indice in range(1, pessoas_fila):
                    fila[indice-1] = fila[indice]
                pessoas_fila -= 1
                fila[pessoas_fila] = None
            else:
                print("A fila está vazia!")
                
            input("Pressione qualquer tecla para continuar...")

        case 2:
            escolha_fila = str(input("Deseja adicionar cliente à fila prioritária? (S/N): ")).upper()
            if escolha_fila == "S":
                if pessoas_fila_prioritaria == LIMITE:
                    print("Fila prioritaria cheia!")
                    input("Pressione qualquer tecla para continuar...")
                else:
                    fila_prioritaria[pessoas_fila_prioritaria] = (str(input("Digite o nome do cliente: ")))
                    pessoas_fila_prioritaria += 1
                    input("Pressione qualquer tecla para continuar...")
            elif escolha_fila == "N":
                if pessoas_fila == LIMITE:
                    print("Fila normal cheia!")
                    input("Pressione qualquer tecla para continuar...")
                else:
                    fila[pessoas_fila] = (str(input("Digite o nome do cliente: ")))
                    pessoas_fila += 1
                    input("Pressione qualquer tecla para continuar...")
            else:
                print("Escolha somente S/N...")
                input("Pressione qualquer tecla para continuar...")

        case 3:
            if pessoas_fila_prioritaria == 0:
                print("A fila prioritária está vazia!")
            else:
                print("=== Fila Prioritária ===")
                for indice, pessoa in enumerate(fila_prioritaria[:pessoas_fila_prioritaria]):
                    print(f"#{indice:02d}. {pessoa}")
            if pessoas_fila == 0:
                print("A fila normal está vazia!")
            else:
                print("=== Fila ===")
                for indice, pessoa in enumerate(fila[:pessoas_fila]):
                    print(f"#{indice:02d}. {pessoa}")
            input("Pressione qualquer tecla para continuar...")
        case 0:
            break
