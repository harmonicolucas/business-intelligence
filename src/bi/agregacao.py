"""Totais por mes e por produto."""

from collections import defaultdict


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
    crescimento = None
    if len(meses) >= 2 and meses[0]["receita"]:
        crescimento = round((meses[-1]["receita"] - meses[0]["receita"]) / meses[0]["receita"], 4)
    return {
        "total": round(total, 2),
        "ticket_medio": round(total / len(linhas), 2) if linhas else 0.0,
        "por_mes": meses,
        "top_produto": {"nome": top_nome, "receita": round(por_produto[top_nome], 2)} if top_nome else None,
        "crescimento": crescimento,
    }
