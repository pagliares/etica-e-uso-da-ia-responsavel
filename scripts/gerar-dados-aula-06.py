"""Gera as duas tabelas fictícias do laboratório da aula 6.

Uso: python3 scripts/gerar-dados-aula-06.py
Saída: aulas/aula-06/dados/pesquisa_sem_nomes.csv e lista_corrida.csv

Todas as pessoas, bairros e respostas são inventados. Os slides e o notebook da
aula 6 citam resultados destas tabelas: se mudar algo aqui, confira os dois.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(2027)
SAIDA = Path(__file__).resolve().parent.parent / "aulas" / "aula-06" / "dados"

BAIRROS = {"Norte": ["Jardim Aurora", "Vila Nova", "Alto da Serra"],
           "Sul": ["Lagoa", "Boa Vista", "Estação"]}
CURSOS = ["Dados", "Economia", "Contábeis", "Atuária"]
FAIXAS = [(2003, 2005), (2006, 2008)]
MOTIVOS = ["Rotina", "Gripe", "Ansiedade", "Insônia", "Enxaqueca"]
PESOS = [35, 25, 18, 12, 10]
NOMES = """Alice Bruno Camila Diego Elisa Fábio Gabriela Heitor Isabela João Karina Lucas
Marina Nicolas Olívia Paulo Renata Samuel Tainá Vitor Yasmin André Bianca Caio Daniela
Eduardo Fernanda Gustavo Helena Igor Júlia Leandro Mariana Otávio Priscila Rafael Sofia
Tiago Valéria William""".split()
SOBRENOMES = """Abreu Barros Campos Duarte Esteves Farias Guedes Horta Lacerda Macedo
Nogueira Paiva Queiroz Rezende Sales Teles Uchoa Valadares""".split()


def nascimento(faixa):
    inicio, fim = date(faixa[0], 1, 1), date(faixa[1], 12, 31)
    return inicio + timedelta(days=random.randrange((fim - inicio).days + 1))


# Cada combinação de curso, zona e faixa de nascimento tem de 5 a 14 pessoas.
pessoas, usados = [], set()
for curso in CURSOS:
    for zona, bairros in BAIRROS.items():
        for faixa in FAIXAS:
            homogeneo = (curso, zona, faixa) == ("Atuária", "Sul", (2003, 2005))
            for _ in range(5 if homogeneo else random.randint(6, 14)):
                while True:
                    p = [curso, random.choice(bairros), nascimento(faixa)]
                    if (p[1], p[2]) not in usados:
                        break
                usados.add((p[1], p[2]))
                # Num dos grupos, todos deram a mesma resposta.
                motivo = "Ansiedade" if homogeneo else random.choices(MOTIVOS, PESOS)[0]
                pessoas.append(p + [motivo])

# Marina, a colega procurada no notebook, e um par de gêmeos com respostas diferentes.
pessoas.append(["Dados", "Lagoa", date(2007, 3, 14), "Insônia"])
pessoas.append(["Economia", "Vila Nova", date(2006, 9, 2), "Gripe"])
pessoas.append(["Economia", "Vila Nova", date(2006, 9, 2), "Ansiedade"])
marina, gemeo = pessoas[-3], pessoas[-1]

nomes = [f"{n} {random.choice(SOBRENOMES)}" for n in NOMES if n not in ("Marina", "Caio")]
random.shuffle(nomes)
# Garante que uma pessoa do grupo homogêneo esteja na lista da corrida.
do_grupo = next(p for p in pessoas if p[0] == "Atuária" and p[3] == "Ansiedade"
                and p[1] in BAIRROS["Sul"] and p[2].year <= 2005)
outros = [p for p in pessoas[:-3] if p is not do_grupo]
corredores = [marina, gemeo, do_grupo] + random.sample(outros, 25)
lista = [("Marina Sales", marina), ("Caio Rezende", gemeo)] + list(zip(nomes, corredores[2:]))
lista = [[n, p[1], p[2]] for n, p in lista]
# Corredores que não responderam à pesquisa.
for nome in nomes[26:38]:
    while True:
        b, d = random.choice(sum(BAIRROS.values(), [])), nascimento((2003, 2008))
        if (b, d) not in usados:
            break
    lista.append([nome, b, d])

random.shuffle(pessoas)
lista.sort(key=lambda r: r[0])
SAIDA.mkdir(parents=True, exist_ok=True)
for arquivo, cabecalho, linhas in [
    ("pesquisa_sem_nomes.csv", ["curso", "bairro", "nascimento", "motivo"], pessoas),
    ("lista_corrida.csv", ["nome", "bairro", "nascimento"], lista),
]:
    with open(SAIDA / arquivo, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cabecalho)
        w.writerows(linhas)
    print(arquivo, len(linhas), "linhas")
