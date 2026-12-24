"""
Gerenciador de tarefas em Python.

Programa de linha de comando para adicionar, listar, concluir
 e remover tarefas, salvando tudo no arquivo tarefas.json.
"""

import json
import os

ARQUIVO = "tarefas.json"


def carregar_tarefas():
    """Lê as tarefas salvas no arquivo JSON (ou retorna lista vazia)."""
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def salvar_tarefas(tarefas):
    """Salva a lista de tarefas no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)


def adicionar_tarefa(tarefas):
    """Pede o nome da tarefa e adiciona à lista como pendente."""
    nome = input("Nome da tarefa: ").strip()
    if nome:
        tarefas.append({"nome": nome, "concluida": False})
        salvar_tarefas(tarefas)
        print("Tarefa adicionada!")
    else:
        print("O nome não pode ficar vazio.")


def listar_tarefas(tarefas):
    """Mostra todas as tarefas com número e status."""
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for numero, tarefa in enumerate(tarefas, start=1):
        status = "concluída" if tarefa["concluida"] else "pendente"
        print(f"{numero}. {tarefa['nome']} [{status}]")


def escolher_tarefa(tarefas):
    """Lista as tarefas e pede o número de uma delas."""
    listar_tarefas(tarefas)
    if not tarefas:
        return None
    try:
        numero = int(input("Número da tarefa: "))
    except ValueError:
        print("Digite um número válido.")
        return None
    if 1 <= numero <= len(tarefas):
        return numero - 1  # a lista começa no índice 0
    print("Número fora da lista.")
    return None


def concluir_tarefa(tarefas):
    """Marca a tarefa escolhida como concluída."""
    indice = escolher_tarefa(tarefas)
    if indice is not None:
        tarefas[indice]["concluida"] = True
        salvar_tarefas(tarefas)
        print("Tarefa concluída!")


def remover_tarefa(tarefas):
    """Remove a tarefa escolhida da lista."""
    indice = escolher_tarefa(tarefas)
    if indice is not None:
        removida = tarefas.pop(indice)
        salvar_tarefas(tarefas)
        print(f"Tarefa '{removida['nome']}' removida.")


def mostrar_menu():
    print("\n=== Gerenciador de Tarefas ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("0 - Sair")


def main():
    tarefas = carregar_tarefas()
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            remover_tarefa(tarefas)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    main()
