"""Resumo de vendas."""

from .agregacao import resumo
from .leitura import carregar
from .relatorio import texto

__all__ = ["carregar", "resumo", "texto"]
