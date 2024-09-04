"""Resume vendas mensais a partir de um CSV."""

import csv
from collections import defaultdict
from pathlib import Path


def carregar(origem):
    linhas = []
    with Path(origem).open(encoding="utf-8", newline="") as ficheiro:
        for row in csv.DictReader(ficheiro):
            linhas.append({
                "data": row["data"],
                "produto": row["produto"],
                "quantidade": int(row["quantidade"]),
                "preco": float(row["preco"]),
            })
    return linhas


def resumo(linhas):
    por_mes = defaultdict(float)
    por_produto = defaultdict(float)
    total = 0.0
    for linha in linhas:
        receita = linha["quantidade"] * linha["preco"]
        total += receita
        por_mes[linha["data"][:7]] += receita
        por_produto[linha["produto"]] += receita
    top_nome = max(por_produto, key=por_produto.get) if por_produto else None
    meses = [{"mes": mes, "receita": round(valor, 2)} for mes, valor in sorted(por_mes.items())]
    return {
        "total": round(total, 2),
        "ticket_medio": round(total / len(linhas), 2) if linhas else 0.0,
        "por_mes": meses,
        "top_produto": {"nome": top_nome, "receita": round(por_produto[top_nome], 2)} if top_nome else None,
    }


def texto(resultado):
    linhas = [
        f"Total: {resultado['total']:.2f} MT",
        f"Ticket medio: {resultado['ticket_medio']:.2f} MT",
    ]
    if resultado["top_produto"]:
        top = resultado["top_produto"]
        linhas.append(f"Produto em destaque: {top['nome']} ({top['receita']:.2f} MT)")
    for mes in resultado["por_mes"]:
        linhas.append(f"{mes['mes']}: {mes['receita']:.2f} MT")
    return "\n".join(linhas)


if __name__ == "__main__":
    import sys

    caminho = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    print(texto(resumo(carregar(caminho))))
