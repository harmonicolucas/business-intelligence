"""Texto curto para a consola."""


def texto(resultado):
    linhas = [
        f"Total: {resultado['total']:.2f} MT",
        f"Ticket medio: {resultado['ticket_medio']:.2f} MT",
    ]
    if resultado["top_produto"]:
        top = resultado["top_produto"]
        linhas.append(f"Produto em destaque: {top['nome']} ({top['receita']:.2f} MT)")
    if resultado.get("crescimento") is not None:
        linhas.append(f"Crescimento do primeiro ao ultimo mes: {resultado['crescimento']:.2%}")
    for mes in resultado["por_mes"]:
        linhas.append(f"{mes['mes']}: {mes['receita']:.2f} MT")
    return "\n".join(linhas)
