import json

def carregar_tarefas():
    try:
        with open("tarefas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
        
    except FileNotFoundError:
        return []

def salvar_tarefas():
    with open("tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefas,arquivo,ensure_ascii=False, indent=4)

tarefas = carregar_tarefas()

def adicionar_tarefa():
    titulo = input ("Digite uma tarefa: ").strip()

    if not titulo:
        print("O título da tarefa não pode ficar vazio.")
        return

    tarefa = {
        "titulo": titulo,
        "concluida": False
    }

    tarefas.append(tarefa)

    salvar_tarefas()

    print("Tarefa adicionada com sucesso!")


def listar_tarefas(filtro=None):
    if not tarefas:
        print("\nNenhuma tarefa cadastrada.")
        return
    
    print("\nSuas Tarefas:")

    encontrou_tarefas=False

    for numero,tarefa in enumerate(tarefas, start=1):
        if filtro == "pendentes" and tarefa ["concluida"]:
            continue

        if filtro == "concluidas" and not tarefa ["concluida"]:
            continue

        if tarefa["concluida"]:
            status = "Concluída"

        else:
            status = "Pendente"

        print(f"{numero}. {tarefa['titulo']} - {status}")

        encontrou_tarefas = True

        if not encontrou_tarefas:
            print("Nenhuma tarefa encontrada nesse filtro.")

def obter_indice_tarefa(mensagem):
    if not tarefas:
        print("\nNenhuma tarefa cadastrada.")
        return None

    listar_tarefas()

    try:
        numero = int(input(mensagem))

    except ValueError:
        print("Digite apenas um número.")
        return None

    if numero < 1 or numero > len(tarefas):
        print("Número de tarefas inválido.")
        return None
    
    return numero - 1


def concluir_tarefa():
    indice = obter_indice_tarefa("\nDigite o número da tarefa concluída: ")

    if indice is None:
        return

    tarefa = tarefas[indice]

    tarefa["concluida"] = True

    salvar_tarefas()

    print("Parabéns, tarefa concluída com sucesso!")

def remover_tarefa():
    indice = obter_indice_tarefa("\nDigite o número da tarefa que deseja remover: ")

    if indice is None:
        return

    tarefa_removida = tarefas.pop(indice)
    
    salvar_tarefas()

    print(f"Tarefa removida: {tarefa_removida['titulo']}")

def editar_tarefa():
    indice = obter_indice_tarefa("\nDigite o número da tareda que deseja editar: ")

    if indice is None:
        return

    #busca o dicionario da tarefa que sera editada
    tarefa = tarefas[indice]

    novo_titulo = input (
        f"\nNovo titulo para '{tarefa['titulo']}': "
    ).strip()

    if not novo_titulo:
        print("O título da tarefa não pode ficar vazio.")
        return

    titulo_antigo  = tarefa ["titulo"]

    tarefa ["titulo"] = novo_titulo

    salvar_tarefas()

    print(f"Tarefa alterada: '{titulo_antigo}' ⟶ '{novo_titulo}'")

def executar_menu():
    while True:
        print("\n── GERENCIADOR DE TAREFAS ──")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Concluir Tarefa")
        print("4. Remover Tarefa")
        print("5. Listar Tarefas Pendentes")
        print ("6. Listar Tarefas Concluídas")
        print ("7. Editar Tarefas")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            concluir_tarefa()
        elif opcao == "4":
            remover_tarefa()
        elif opcao == "5":
            listar_tarefas("pendentes")
        elif opcao == "6":
            listar_tarefas("concluidas")
        elif opcao == "7":
            editar_tarefa()
        elif opcao == "0":
            print("Até mais!")
            break
        else: 
            print("Opção Inválida. Tente novamente.")

executar_menu()