"""Exercício offline com alertas fictícios de um único dia."""
import csv
from datetime import datetime
from pathlib import Path


def horario(evento):
    return datetime.strptime(evento["hora"], "%H:%M:%S")


def correlacionar(eventos, janela=60):
    """Liga cada conexão ao alerta anterior mais recente do mesmo processo e PC."""
    ultimos = {}
    for evento in sorted(eventos, key=horario):
        chave = evento["dispositivo"], evento["processo"]
        if evento["tipo"] == "alerta_de_captura":
            ultimos[chave] = evento
        elif evento["tipo"] == "conexao_externa" and chave in ultimos:
            anterior = ultimos[chave]
            segundos = int((horario(evento) - horario(anterior)).total_seconds())
            if 0 < segundos <= janela:
                yield anterior["id"], evento["id"], segundos


if __name__ == "__main__":
    with Path(__file__).with_name("eventos.csv").open(encoding="utf-8-sig", newline="") as entrada:
        eventos = list(csv.DictReader(entrada))
    casos = list(correlacionar(eventos))
    print(f"Eventos lidos: {len(eventos)} | Pares para revisar: {len(casos)}")
    for inicio, fim, intervalo in casos:
        print(f"{inicio} -> {fim} | intervalo de {intervalo} s")
