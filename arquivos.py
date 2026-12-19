"""Avalia contagens fictícias. Nenhum arquivo do usuário é examinado."""
import csv
from pathlib import Path


def sinalizar(alterados, ilegiveis):
    if not 0 <= ilegiveis <= alterados:
        raise ValueError("Contagens incompatíveis")
    return alterados >= 10 and ilegiveis > 0


if __name__ == "__main__":
    with Path(__file__).with_suffix(".csv").open(encoding="utf-8-sig", newline="") as entrada:
        for linha in csv.DictReader(entrada):
            alerta = sinalizar(int(linha["alterados"]), int(linha["ilegíveis"]))
            print(linha["caso"], "revisar" if alerta else "sem alerta pela regra")
