"""Le a folha de vendas."""

import csv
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
