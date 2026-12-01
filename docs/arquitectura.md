# Arquitectura

| Modulo | Papel |
| --- | --- |
| `leitura.py` | CSV para lista de dicionarios com tipos ja convertidos. |
| `agregacao.py` | As metricas. Nao escreve texto. |
| `relatorio.py` | O texto da consola. |
| `dados/vendas.csv` | Loja de exemplo, de setembro de 2024 a novembro de 2025. |

```
PYTHONPATH=src python3 -m bi
PYTHONPATH=src python3 tests/test_bi.py
```

Nao ha base de dados. Trocar o periodo e trocar o CSV.
