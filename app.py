import json
import os
from datetime import datetime

ARQUIVO = "tarefas.json"


# ==========================
# Salvar e carregar arquivos
# ==========================

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []


def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(
            tarefas,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


# ==========================
# Funcionalidades
# ==========================

def criar_tarefa(tarefas):
    titulo = input("Título: ")
    descricao = input("Descrição: ")
    categoria = input("Categoria: ")
    prioridade = input("Prioridade (Baixa/Média/Alta): ")
    prazo = input("Prazo (dd/mm/aaaa): ")

    tarefa = {
        "id": len(tarefas) + 1,
        "titulo": titulo,
        "descricao": descricao,
        "categoria": categoria,
        "prioridade": prioridade,
        "status": "Pendente",
        "data_criacao": datetime.now().strftime("%d/%m/%Y"),
        "prazo": prazo
    }

    tarefas.append(tarefa)
    salvar_tarefas(tarefas)

    print("✅ Tarefa criada com sucesso!")


def listar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    print("\n===== TAREFAS =====")

    for tarefa in tarefas:
        print("-" * 40)
        print(f"ID: {tarefa['id']}")
        print(f"Título: {tarefa['titulo']}")
        print(f"Descrição: {tarefa['descricao']}")
        print(f"Categoria: {tarefa['categoria']}")
        print(f"Prioridade: {tarefa['prioridade']}")
        print(f"Status: {tarefa['status']}")
        print(f"Criada em: {tarefa['data_criacao']}")
        print(f"Prazo: {tarefa['prazo']}")


def concluir_tarefa(tarefas):
    id_tarefa = int(input("Digite o ID da tarefa: "))

    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefa["status"] = "Concluída"
            salvar_tarefas(tarefas)
            print("✅ Tarefa concluída!")
            return

    print("❌ Tarefa não encontrada.")


def excluir_tarefa(tarefas):
    id_tarefa = int(input("Digite o ID da tarefa: "))

    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefas.remove(tarefa)
            salvar_tarefas(tarefas)
            print("✅ Tarefa excluída!")
            return

    print("❌ Tarefa não encontrada.")


def buscar_tarefa(tarefas):
    pesquisa = input("Pesquisar tarefa: ").lower()

    encontrou = False

    for tarefa in tarefas:
        if pesquisa in tarefa["titulo"].lower():
            encontrou = True

            print("-" * 40)
            print(f"ID: {tarefa['id']}")
            print(f"Título: {tarefa['titulo']}")
            print(f"Status: {tarefa['status']}")
            print(f"Prioridade: {tarefa['prioridade']}")
            print(f"Prazo: {tarefa['prazo']}")

    if not encontrou:
        print("Nenhuma tarefa encontrada.")


# ==========================
# Programa Principal
# ==========================

tarefas = carregar_tarefas()

while True:
    print("""
======== GERENCIADOR DE TAREFAS ========

1 - Criar Tarefa
2 - Listar Tarefas
3 - Buscar Tarefa
4 - Concluir Tarefa
5 - Excluir Tarefa
6 - Sair
""")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        criar_tarefa(tarefas)

    elif opcao == "2":
        listar_tarefas(tarefas)

    elif opcao == "3":
        buscar_tarefa(tarefas)

    elif opcao == "4":
        concluir_tarefa(tarefas)

    elif opcao == "5":
        excluir_tarefa(tarefas)

    elif opcao == "6":
        print("Sistema encerrado.")
        break

    else:
        print("❌ Opção inválida.")