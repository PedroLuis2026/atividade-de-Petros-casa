import os
from time import sleep

vermelho = "\033[31m"
verde = "\033[32m"
reset = "\033[m"

tabela_nome = []
tabela_horarios = ["7:00", "8:00", "9:00", "10:00", "11:00", "13:00", "14:00", "15:00", "16:00"]
status_horarios = ["Livre"] * len(tabela_horarios)
resposta = ""
resposta_horarios = ""

while True:
    print(f"{"ATENDIMENTO":=^30}")
    print("1 - Listar nomes")
    print("2 - Horários")
    print("3 - Nomes listados")
    print("4 - Horários marcados")
    print("5 - Sair")
    print("=" * 30) 
    resposta = input("Digite entre as opções: ")
    if resposta not in ["1", "2", "3", "4", "5"]:
        print(f"{vermelho}Opção inexistente{reset}")
        sleep(2)
        continue
    print("=" * 30)
    if resposta == "1":
        nome = input("Digite um nome: ")
        if nome.strip():
            tabela_nome.append(nome.title())
            print(f"{verde}Nome Registrado{reset}")
            sleep(2)
        else:    
            print(f"{vermelho}Nome inválido!{reset}")
            sleep(2)
    elif resposta == "2":
        print(f"{"HORÁRIOS DISPONIVEIS":=^30}")
        for i, h in enumerate(tabela_horarios):
            status = status_horarios[i]
            cor = verde if status == "Livre" else vermelho
            print (f"{i + 1}. {h} -> {cor}{status}{reset}")
    elif resposta == "3":
        print(f"{"LISTA DE NOMES":=^30}")
        if not tabela_nome:
            print("Nenhum nome registrado.")
        else:
            for t, n in enumerate(tabela_nome, 1):
                print(f" {t}. {n}")
    
    elif resposta == "4":
        resposta_horarios = input("Digite qual dos horários você quer marcar: ")
        if resposta_horarios.isdigit():
            indice = int(resposta_horarios) - 1
            if 0 <= indice < len(tabela_horarios):
                if status_horarios[indice] == "Livre":
                    nome_reserva = tabela_nome
                    nome_reserva = input(f"Nome para o horário das {tabela_horarios[indice]}: ")
                    if nome_reserva not in tabela_nome:
                        print(f"{vermelho}Nome não registrado.{reset}")
                    else:
                        status_horarios[indice] = nome_reserva
                        print(f"{verde}Horário marcado com sucesso!{reset}")
                else:
                    print(f"{vermelho}Este horário já está ocupado por {status_horarios[indice]}{reset}")
            else:
                print(f"{vermelho}Número fora da lista!{reset}")
        else:
            print(f"{vermelho}Entrada inválida! Digite apenas o número.{reset}")
        sleep(2)
    
    elif resposta == "5":
        print("Até mais, volte sempre!")
        break
        

