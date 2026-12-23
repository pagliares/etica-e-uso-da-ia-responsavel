"""Gera a tabela fictícia do laboratório da aula 14.

Uso: python3 scripts/gerar-dados-aula-14.py
Saída: aulas/aula-14/dados/bolsa_piloto.csv

Todas as pessoas são inventadas. As quantidades por faixa de pontos foram
escolhidas para que cada par de notas de corte iguale uma medida de justiça e
desiguale as outras. Os slides e o notebook da aula 14 citam esses resultados:
se mudar algo aqui, confira os dois.
"""
import csv
import random
from pathlib import Path

random.seed(2027)
SAIDA = Path(__file__).resolve().parent.parent / "aulas" / "aula-14" / "dados"

# (menor ponto, maior ponto, quantos concluíram, quantos não concluíram)
FAIXAS = {
    "diurno": [(70, 95, 55, 12), (60, 69, 35, 18), (50, 59, 12, 12), (40, 49, 9, 13), (15, 39, 9, 25)],
    "noturno": [(70, 95, 30, 7), (60, 69, 15, 8), (50, 59, 15, 15), (40, 49, 10, 20), (15, 39, 10, 70)],
}

linhas = []
for turno, faixas in FAIXAS.items():
    for menor, maior, sim, nao in faixas:
        for concluiu, quantos in [("sim", sim), ("não", nao)]:
            linhas += [[turno, random.randint(menor, maior), concluiu] for _ in range(quantos)]

random.shuffle(linhas)
SAIDA.mkdir(parents=True, exist_ok=True)
with open(SAIDA / "bolsa_piloto.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["turno", "pontos", "concluiu"])
    w.writerows(linhas)
print("bolsa_piloto.csv", len(linhas), "linhas")
