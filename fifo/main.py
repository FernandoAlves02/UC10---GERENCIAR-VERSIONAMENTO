import os

LIMITE = 6
pessoas_fila = 0
fila = [None] * LIMITE
 


while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Bem vindo ao Mac! Nosso limite na fila é de {LIMITE} pessoas.")
    escolha = int(input("Escolha uma opção abaixo: \n 1 - Atender próximo da fila \n 2 - Cadastrar cliente \n 3 - Mostrar Fila \n 0 - Sair \n Opção: "))

    match escolha:
        case 1:
            if fila == 0:
                print("A fila está vazia!")
            else:
                print(f"{fila[0]} Está sendo atendido!")
                for indice in range(1, pessoas_fila):
                    fila[indice-1] = fila[indice]
                pessoas_fila -= 1
                fila[pessoas_fila] = None
                
            input("Pressione qualquer tecla para continuar...")

        case 2:
            if pessoas_fila == LIMITE:
                print("Fila cheia!")
                input("Pressione qualquer tecla para continuar...")
            else:
                fila[pessoas_fila] = (str(input("Digite o nome do cliente: ")))
                pessoas_fila += 1
                input("Pressione qualquer tecla para continuar...")

        case 3:
            if fila == 0:
                print("A fila está vazia!")
            else:
                print("=== Fila ===")
                for indice, pessoa in enumerate(fila[:pessoas_fila]):
                    print(f"#{indice:02d}. {pessoa}")
            input("Pressione qualquer tecla para continuar...")
        case 0:
            break
