# Ética e uso da IA responsável

Repositório da disciplina Ética e uso da IA responsável (30h), do 2º período do Bacharelado em Ciência de Dados do Instituto de Ciências Sociais Aplicadas (ICSA) da UNIFAL-MG, campus Varginha (2027/02).

**Professor:** Rodrigo Martins Pagliares (ICSA/UNIFAL-MG)

**Site da disciplina:** <https://pagliares.github.io/etica-e-uso-da-ia-responsavel/>

O material fica neste repositório e é publicado como site pelo GitHub Pages a cada push na branch `main`.

## Estrutura

```
_quarto.yml               configuração do site (Quarto)
index.qmd                 página inicial
cronograma.qmd            cronograma do semestre
_cronograma_tabela.md     tabela do cronograma (incluída em cronograma.qmd)
estudo.qmd                regra e plano do estudo em casa (1h40 por aula)
avaliacao.qmd             pontos, autoavaliação justificada e uso de IA
ambiente.qmd              como usar o Colab nos dois laboratórios
referencias.qmd           bibliografia e legislação
professor.qmd             apresentação do professor
aulas/aula-NN/index.qmd   página da aula: conteúdo, materiais, entregas, estudo em casa
aulas/aula-06/laboratorio.ipynb   notebook do laboratório; as tabelas fictícias estão em dados/ (`scripts/gerar-dados-aula-06.py`)
aulas/aula-14/laboratorio.ipynb   idem, com a tabela gerada por `scripts/gerar-dados-aula-14.py`
exercicios/               enunciados dos três exercícios
projeto/                  enunciado do seminário em grupo
recursos/                 estilos do site e dos slides, capa e fundos (`scripts/gerar-fundo-slides.py` gera o dos slides)
scripts/                  geração da capa, dos fundos, dos slides em PDF e do mapa de progresso
DECISOES.md               registro das decisões de planejamento
MAPA_FONTES.md            ementa × bibliografia (apoio ao professor; não entra no site)
.github/workflows/        publicação automática do site
```

## Para o professor

### Pré-visualizar o site

Instale o [Quarto](https://quarto.org/docs/get-started/) e rode `quarto preview`.

### Mudar uma data

Cada data aparece na tabela `_cronograma_tabela.md` e no subtítulo da página da aula. As entregas aparecem também em `exercicios/`, `projeto/index.qmd`, `avaliacao.qmd` e `estudo.qmd`. Procure a data antiga no repositório inteiro antes de publicar.

### Criar os slides de uma aula

Crie `aulas/aula-NN/slides.qmd` com este cabeçalho:

```yaml
---
title: "Ética e uso da IA responsável"
subtitle: "Bacharelado em Ciência de Dados · 2027/02"
pagetitle: "Aula NN · Título da aula"
author:
  - name: "Prof. Rodrigo Martins Pagliares"
    affiliation: "Instituto de Ciências Sociais Aplicadas (ICSA) · UNIFAL-MG"
title-slide-attributes:
  data-background-image: ../../recursos/capa/capa-orbitas.svg
  data-background-size: cover
  data-background-color: "#08292a"
format:
  revealjs:
    slide-number: true
    history: false
    footer: "[← Página da aula](index.html) · [Slides em PDF](slides.pdf) · [Site da disciplina](../../index.html)"
    css: ../../recursos/slides.css
---
```

Depois, troque o texto de **Materiais** na página da aula por:

```markdown
- [Slides](slides.qmd) · [baixar em PDF](slides.pdf){download="etica-ia-aula-NN-slides.pdf"}
```

O `slides.pdf` é gerado na publicação por `scripts/slides-pdf.js`.

### Mapa de progresso

Na publicação, `scripts/mapa-progresso-pdf.js` gera `mapa-de-progresso.pdf` a partir das tabelas **Estudo em casa** das páginas das aulas, da tabela de `estudo.qmd` e da coluna Entregas de `_cronograma_tabela.md`.

### Publicação (configuração única)

Em **Settings → Pages**, escolha **Source: GitHub Actions**. Depois disso, cada push na `main` publica o site.

## Licença

O código está sob a licença MIT (ver [LICENSE](LICENSE)).
