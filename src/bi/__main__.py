import sys
from pathlib import Path

from .leitura import carregar
from .agregacao import resumo
from .relatorio import texto


def main(argv):
    caminho = argv[1] if len(argv) > 1 else str(Path(__file__).resolve().parents[2] / "dados" / "vendas.csv")
    print(texto(resumo(carregar(caminho))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
