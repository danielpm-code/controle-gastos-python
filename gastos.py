import csv
import os
from datetime import date

ARQUIVO = os.path.join(os.path.dirname(__file__), "gastos.csv")
CAMPOS = ["data", "descricao", "categoria", "valor"]


def carregar():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def salvar(gastos):
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(gastos)


def adicionar(descricao, categoria, valor):
    gastos = carregar()
    gastos.append({
        "data": date.today().isoformat(),
        "descricao": descricao,
        "categoria": categoria,
        "valor": f"{valor:.2f}",
    })
    salvar(gastos)


def total_por_categoria(gastos):
    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totais[categoria] = totais.get(categoria, 0) + float(gasto["valor"])
    return totais


def mostrar_resumo():
    gastos = carregar()
    if not gastos:
        print("Nenhum gasto registrado ainda.")
        return

    for gasto in gastos:
        print(f'{gasto["data"]}  {gasto["descricao"]:<25} '
              f'{gasto["categoria"]:<15} R$ {float(gasto["valor"]):.2f}')

    print("\nTotal por categoria:")
    for categoria, total in total_por_categoria(gastos).items():
        print(f"  {categoria}: R$ {total:.2f}")

    geral = sum(float(g["valor"]) for g in gastos)
    print(f"\nTotal geral: R$ {geral:.2f}")


def main():
    while True:
        print("\n1 - Adicionar gasto")
        print("2 - Ver resumo")
        print("3 - Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            descricao = input("Descricao: ").strip()
            categoria = input("Categoria: ").strip()
            try:
                valor = float(input("Valor: ").replace(",", "."))
            except ValueError:
                print("Valor invalido.")
                continue
            adicionar(descricao, categoria, valor)
            print("Gasto registrado.")
        elif opcao == "2":
            mostrar_resumo()
        elif opcao == "3":
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()
