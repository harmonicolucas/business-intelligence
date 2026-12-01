# Metricas

Cada linha de `dados/vendas.csv` tem data, produto, quantidade e preco unitario. A receita da linha e quantidade vezes preco.

| Metrica | Definicao |
| --- | --- |
| total | Soma da receita de todas as linhas. |
| ticket medio | Total a dividir pelo numero de linhas, nao pelo numero de unidades. |
| por mes | Soma da receita das linhas cujo `data` comeca por `AAAA-MM`. |
| produto em destaque | Produto com maior receita acumulada. Empate fica com o primeiro maximo. |
| crescimento | `(ultimo mes - primeiro mes) / primeiro mes`. Nao e uma taxa mensal composta. |

Os meses saem ordenados. Nao se preenchem meses sem vendas.
