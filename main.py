import json
import os

ARQUIVO = "tasks.json"

def carregar():
    if not os.path.exists(ARQUIVO):
        return []
    return json.load(open(ARQUIVO, "r"))

def salvar(tarefas):
    json.dump(tarefas, open(ARQUIVO, "w"), indent=4)

def listar(tarefas):
    for i, t in enumerate(tarefas):
        status = "✔" if t["done"] else "✖"
        print(f"{i+1}. {t['task']} [{status}]")

def adicionar(tarefas):
    nome = input("Nova tarefa: ")
    tarefas.append({"task": nome, "done": False})

def concluir(tarefas):
    idx = int(input("Número da tarefa: ")) - 1
    tarefas[idx]["done"] = True

def main():
    tarefas = carregar()

    while True:
        print("\n1-Listar  2-Adicionar  3-Concluir  0-Sair")
        op = input("Opção: ")

        if op == "1": listar(tarefas)
        elif op == "2": adicionar(tarefas)
        elif op == "3": concluir(tarefas)
        elif op == "0": break

        salvar(tarefas)

if __name__ == "__main__":
    main()