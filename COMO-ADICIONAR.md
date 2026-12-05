# Guia: Como Adicionar Itens nas Seções da Home

Este guia explica como adicionar novos itens (projetos, publicações, treinamentos, capacitação) nas seções dinâmicas da página home.

## 📋 Índice

- [Projetos de Pesquisa](#projetos-de-pesquisa)
- [Publicações](#publicações)
- [Linhas de Pesquisa (Treinamentos)](#linhas-de-pesquisa-treinamentos)
- [Capacitação](#capacitação)
- [Pesquisas Científicas (PDFs de artigos)](#pesquisas-científicas-pdfs-de-artigos)
- [Referência do Template](#referência-do-template)
- [Instalação e Configuração do Plugin](#instalação-e-configuração-do-plugin)
- [Como Testar e Executar Localmente](#como-testar-e-executar-localmente)
- [Versão em Inglês (English Version)](#versão-em-inglês-english-version)

---

## Projetos de Pesquisa

### Onde criar:
```
docs/projects/nome-do-projeto.md
```

### Estrutura do arquivo:

```yaml
---
title: "Nome do Projeto"
image: "assets/img/nome-da-imagem.png"
link: "https://link-do-projeto.com"
order: 1
description: "Descrição do projeto que aparece no card"
financing: "Fonte de financiamento"  # Opcional
partner: "Nome do parceiro"          # Opcional
text_logo: "Nome"                    # Opcional: se não tiver imagem, mostra texto
---
```

### Campos disponíveis:

| Campo | Obrigatório | Descrição | Onde aparece no template |
|-------|-------------|-----------|--------------------------|
| `title` | Sim | Título do projeto | Linha 33: `{{ proj.title }}` |
| `description` | Sim | Descrição do projeto | Linha 34: `{{ proj.description }}` |
| `link` | Sim | URL do projeto | Linha 45: `{{ proj.link }}` |
| `image` | Condicional | Imagem do projeto | Linha 28: `{{ proj.image }}` |
| `text_logo` | Condicional | Texto alternativo se não tiver imagem | Linha 26: `{{ proj.text_logo }}` |
| `order` | Não | Ordem de exibição (menor = primeiro) | Usado pelo plugin para ordenar |
| `financing` | Não | Fonte de financiamento | Linha 37: `{{ proj.financing }}` |
| `partner` | Não | Nome do parceiro | Linha 42: `{{ proj.partner }}` |

### Página do projeto (período, parceiros e objetivo)

Cada projeto tem uma página própria, aberta pelo nome e pelo "Saiba mais" na lista da Home. Para isso, o arquivo usa `template: projeto.html` e preenche a ficha da parceria:

```yaml
template: projeto.html
translation: /en/projects/nome-do-projeto/   # na versão em inglês: /projects/nome-do-projeto/
lead: "Abertura da página, de 15 a 30 palavras, com um fato concreto."
link_text: "Acessar a plataforma"            # Opcional: texto do botão para o site do projeto
periodo: "Desde 2024"
periodo_nota: "Instrumento da parceria (TED, edital, acordo) e o que mudou depois."
parceiros:
  - nome: "Nome do parceiro"
    papel: "Financiador. O que o parceiro faz no projeto."
    href: "/parceiros/sleeping-giants-brasil/"   # Opcional: só se o parceiro tiver página própria ou site
objetivo: "Para que serve a parceria, numa frase."
```

O texto em markdown depois do front matter aparece abaixo da ficha (o que o projeto entrega, resultados, pesquisas). Faça a mesma página em `docs/en/projects/`, com `lang: en`.

### Exemplo completo:

```yaml
---
title: "Brasil Participativo"
image: "assets/img/bp-logo.png"
link: "https://brasilparticipativo.presidencia.gov.br/"
order: 1
description: "O Brasil Participativo é reconhecido como a maior experiência de participação social digital do Poder Executivo."
financing: "Presidência da República"
partner: "Secretaria Nacional de Participação Social"
---
```

### Referência no template:
- **Arquivo:** `theme/home.html`
- **Loop:** `{% for proj in projects %}`

---

## Publicações

### Onde criar:
```
docs/publications/ano-nome-publicacao.md
```

### Estrutura do arquivo:

```yaml
---
title: "Título da Publicação"
date: 2025-01-15
link: "https://link-para-publicacao.com"
description: "Descrição da publicação"
order: 1
image: "assets/img/publications/nome-imagem.png"  # Opcional
type: ebook                                       # Opcional: "ebook" para animação especial
venue: "Nome do evento/revista"                  # Opcional
template: publicacao.html                         # Recomendado: renderiza o texto em uma página
authors:                                          # Opcional
  - "Autor 1"
  - "Autor 2"
---

Aqui começa a escrita de **todo o seu artigo** utilizando a flexibilidade do *Markdown*! As informações do cabeçalho não precisam ser repetidas pois entram no topo da tela sozinhas.
```

### Campos disponíveis:

| Campo | Obrigatório | Descrição | Onde aparece no template |
|-------|-------------|-----------|--------------------------|
| `title` | Sim | Título da publicação | Card (`home.html`) e título do artigo (`publicacao.html`) |
| `date` | Sim | Data (formato: YYYY-MM-DD) | Card (formatado) e subtítulo do artigo (`publicacao.html`) |
| `link` | Sim | URL da publicação original, ou caminho de um arquivo hospedado no site (ex.: `assets/pdf/arquivo.pdf`, com o arquivo em `theme/assets/pdf/`) | Botão no rodapé da página |
| `link_text` | Não | Texto do botão (padrão: "Ler Artigo Original") | Botão no rodapé da página e no destaque da Home |
| `template`| Recomendado | Usar `publicacao.html` | Informa que ao clicar no item ele abre o artigo formatado |
| `description` | Sim | Descrição da publicação | Resumo no card da Home |
| `order` | Não | Ordem de exibição | Usado pelo plugin para ordenar |
| `image` | Não | Imagem da publicação | Ícone do card e cabeçalho do artigo |
| `type` | Não | `"ebook"`, mostra animação especial | Animação do Card na Home |
| `venue` | Não | Nome do evento/revista (em negrito) | Card da Home |
| `authors` | Não | Lista de autores | Subtítulo do artigo (`publicacao.html`) |
| `featured` | Não | `true` coloca a publicação em destaque na Home, logo abaixo do hero | Seção de destaque (`home.html`) |
| `featured_label` | Não | Selo do destaque (padrão: "Em destaque") | Seção de destaque |
| `featured_stats` | Não | Até 3 números do destaque, cada um com `value` e `label` | Seção de destaque |

> Projetos, linhas de pesquisa e programas de formação aceitam também um campo `summary` (uma linha curta). A Home mostra o `summary` quando existe e o `description` quando não existe, para cada seção caber em uma tela.

### Publicação em destaque na Home

Marque `featured: true` para a publicação aparecer numa faixa escura logo depois do hero, com a capa, o resumo, os números e os botões. Para tirar do destaque, apague a linha ou troque para `false`. Exemplo (`docs/publications/2026-boletim-exercito-do-lula.md`):

```yaml
featured: true
featured_label: "Nova publicação"
featured_stats:
  - value: "619"
    label: "conteúdos com “Exército do Lula” no título"
  - value: "57"
    label: "portais jornalísticos publicaram sobre o canal"
```

A faixa aparece logo depois do hero da Home (`theme/home.html`), em fundo escuro.

### Exemplo completo:

```yaml
---
title: "Dinheiro Público, Código Público"
date: 2019-01-01
authors:
  - "Free Software Foundation Europe"
  - "LabLivre (Tradução)"
link: "https://download.fsfe.org/campaigns/pmpc/PMPC-Modernising-with-Free-Software.pt_br.pdf"
image: "assets/img/publications/dinheiropublico-publication.png"
order: 2
template: publicacao.html
description: "Tradução para o português brasileiro da publicação da FSFE."
---

## Modernização Exige Software Livre

A transição para um governo digital aberto...
Aqui você pode usar a sintaxe **Markdown** para desenvolver ou sumarizar os pontos da publicação!
```

### Referência no template:
- **Arquivo:** `theme/home.html`
- **Loop:** `{% for pub in publications %}`

---

## Linhas de Pesquisa (Treinamentos)

### Onde criar:
```
docs/treinamentos/nome-da-linha.md
```

### Estrutura do arquivo:

```yaml
---
title: "Nome da Linha de Pesquisa"
order: 1
description: "Descrição da linha de pesquisa"
---
```

### Campos disponíveis:

| Campo | Obrigatório | Descrição | Onde aparece no template |
|-------|-------------|-----------|--------------------------|
| `title` | Sim | Título da linha de pesquisa | Linha 123: `{{ item.title }}` |
| `description` | Sim | Descrição da linha | Linha 125: `{{ item.description }}` |
| `order` | Não | Ordem de exibição | Usado pelo plugin para ordenar |

### Exemplo completo:

```yaml
---
title: "DevOps"
order: 1
description: "Estudo e aplicação de práticas, estruturas de times que integram desenvolvimento e operações para melhorar a entrega contínua, qualidade e confiabilidade de software."
---
```

### Referência no template:
- **Arquivo:** `theme/home.html`
- **Loop:** `{% for item in treinamentos %}`

---

## Capacitação

### Onde criar:
```
docs/capacitacao/nome-do-programa.md
```

### Estrutura do arquivo:

```yaml
---
title: "Nome do Programa"
image: "assets/img/nome-logo.png"
order: 1
description: "Descrição do programa de capacitação"
image_class: "capacitacao-logo-contain"  # Opcional: classe CSS para a imagem
financing: "Fonte de financiamento"      # Opcional
link: "https://link-unico.com"          # Opcional: link único
links:                                   # Opcional: múltiplos links
  - text: "Texto do link 1"
    url: "https://link1.com"
  - text: "Texto do link 2"
    url: "https://link2.com"
---
```

### Campos disponíveis:

| Campo | Obrigatório | Descrição | Onde aparece no template |
|-------|-------------|-----------|--------------------------|
| `title` | Sim | Título do programa | Linha 86: `{{ item.title }}` |
| `description` | Sim | Descrição do programa | Linha 88: `{{ item.description }}` |
| `image` | Sim | Logo/imagem do programa | Linha 82: `{{ item.image }}` |
| `order` | Não | Ordem de exibição | Usado pelo plugin para ordenar |
| `image_class` | Não | Classe CSS para a imagem | Linha 83: `{{ item.image_class }}` |
| `financing` | Não | Fonte de financiamento | Linha 92: `{{ item.financing }}` |
| `link` | Condicional | Link único (se não usar `links`) | Linha 102: `{{ item.link }}` |
| `links` | Condicional | Lista de links (se não usar `link`) | Linhas 95-100: `{% for link in item.links %}` |

### Exemplo com link único:

```yaml
---
title: "Programa de Capacitação"
image: "assets/img/programa-logo.png"
order: 1
description: "Descrição do programa"
link: "https://programa.com"
financing: "FAPDF"
---
```

### Exemplo com múltiplos links:

```yaml
---
title: "Big Open Source Siblings (BOSS)"
image: "assets/img/boss-logo.png"
image_class: "capacitacao-logo-contain"
order: 2
description: "A iniciativa BOSS promove a inclusão de pessoas de grupos sub-representados na tecnologia."
links:
  - text: "Prêmio →"
    url: "https://noticias.unb.br/..."
  - text: "Saiba mais →"
    url: "https://github.com/..."
---
```

### Referência no template:
- **Arquivo:** `theme/home.html`
- **Loop:** `{% for item in capacitacao %}`

---

## Pesquisas Científicas (PDFs de artigos)

A página `/pesquisas/` (e `/en/research/`) lista os artigos e relatórios com botão para ler/baixar o PDF. Como o site é estático (GitHub Pages), "subir" um PDF significa colocá-lo no repositório.

### Passo a passo:

1. Coloque o PDF em `docs/assets/pdfs/pesquisas/` (ex.: `2025-meu-artigo.pdf`).
2. Crie `docs/pesquisas/2025-meu-artigo.md` com o frontmatter abaixo.
3. Repita em inglês em `docs/en/research/2025-meu-artigo.md` (mesmo PDF, textos traduzidos).

```yaml
---
title: "Título do Artigo"
date: 2025-09-01
authors:
  - "Autor 1"
  - "Autor 2"
venue: "Nome do evento/revista"   # Opcional
description: "Resumo curto que aparece no card"
pdf: "assets/pdfs/pesquisas/2025-meu-artigo.pdf"
order: 1                          # Opcional
---
```

| Campo | Obrigatório | Descrição |
|-------|-------------|-----------|
| `title` | Sim | Título do artigo |
| `pdf` | Sim | Caminho do PDF, relativo à raiz do site |
| `date` | Não | Data (YYYY-MM-DD), usada só para ordenar; não aparece no card |
| `description` | Recomendado | Resumo mostrado no card |
| `authors` | Não | Lista de autores |
| `venue` | Não | Evento/revista (não aparece no card) |
| `order` | Não | Ordem de exibição (menor = primeiro) |

- **Template:** `theme/pesquisas.html` (cada item em `theme/partials/pesquisa.html`, estilos em `theme/assets/site.css`, busca num script curto no próprio template)
- **Coleções:** `pesquisas` e `pesquisas_en` no `mkdocs.yml`

---

## Referência do Template

### Como funciona:

1. **Plugin coleta os dados:** O plugin `publications` (em `plugins/publications/plugin.py`) coleta automaticamente todos os arquivos `.md` das pastas:
   - `docs/projects/` → variável `projects`
   - `docs/publications/` → variável `publications`
   - `docs/treinamentos/` → variável `treinamentos`
   - `docs/capacitacao/` → variável `capacitacao`

2. **Template renderiza:** O template `theme/home.html` usa loops Jinja2 para renderizar os dados:
   - `{% for proj in projects %}` - Projetos
   - `{% for pub in publications %}` - Publicações
   - `{% for item in treinamentos %}` - Treinamentos
   - `{% for item in capacitacao %}` - Capacitação

3. **Uso de Templates:** Para visualizar arquivos Markdown como páginas completas e bem formatadas em postagens (como no caso das **Publicações**), adicione `template: publicacao.html` ao frontmatter. Se omitido, o plugin pode detectar as urls com uso interno das macros, mas sem estilo de blog nativo.

### Como verificar quais campos usar:

1. Abra o arquivo `theme/home.html`
2. Encontre a seção desejada (veja linhas acima)
3. Procure por `{{ item.campo }}` ou `{{ proj.campo }}` ou `{{ pub.campo }}`
4. Esses são os campos que você pode usar no frontmatter do `.md`

### Dicas:

- ✅ **Ordem:** Use o campo `order` para controlar a ordem de exibição (menor número aparece primeiro)
- ✅ **Opcionais:** Campos marcados como opcionais podem ser omitidos
- ✅ **Imagens:** Coloque as imagens em `theme/assets/img/` ou `docs/assets/img/`
- ✅ **Links:** Use `link` para um único link ou `links` para múltiplos links (apenas em capacitação)
- ✅ **Data:** Para publicações, a data é formatada automaticamente pelo plugin (ex: "Janeiro de 2025")

---

## Instalação e Configuração do Plugin

O plugin responsável por catalogar as pastas (`publications`, `projects`, `capacitacao`, `treinamentos`) foi desenvolvido especificamente para o LabLivre (ambiente local). Ele injeta todo o conteúdo nas tags do tema automaticamente.

### 1. Estrutura de Arquivos Obrigatória
Certifique-se de que a pasta do plugin não seja apagada da raiz do projeto MkDocs:
```text
plugins/
└── publications/
    ├── __init__.py
    └── plugin.py
```

### 2. Habilitação no `mkdocs.yml`
Para o MkDocs reconhecer a existência do script e transformá-lo nos cards HTML, o arquivo principal de configuração declara a ativação do plugin:

```yaml
plugins:
  - search
  - publications: # <-- Nosso plugin local
      collections:
        - name: publications
          path: publications/
          format_date: true
        - name: projects
          path: projects/
          exclude:
            - gsoc-projects/
        - name: capacitacao
          path: capacitacao/
        - name: treinamentos
          path: treinamentos/
```

- **collections**: Para criar novas vitrines dinâmicas para o site, basta adicionar um `name` (variável recebida no HTML via Jinja2) e o `path` correspondente (pasta oficial localizada dentro de `docs/` onde ficam os metadados do `.md`).
- **format_date**: Traduz datas numéricas do Frontmatter para texto formatado em português (Ex: "Julho de 2025").
- **exclude**: Lista de strings de diretórios que o plugin *não deve* registrar para não invadir outros domínios sem a formatação prevista.

---

## Exemplo Rápido

### Adicionar um novo projeto:

1. Crie: `docs/projects/meu-projeto.md`
2. Adicione:
```yaml
---
title: "Meu Projeto"
image: "assets/img/meu-projeto.png"
link: "https://meuprojeto.com"
order: 10
description: "Descrição do meu projeto"
---
```
3. Pronto! O projeto aparecerá automaticamente na home.

---

## Como Testar e Executar Localmente

Para visualizar suas alterações (como a adição de novas publicações e projetos) na prática antes de aplicá-las em produção, você deve testar o sistema na sua máquina.

### 1. Instalação das Dependências
Na raiz do projeto (mesma pasta onde está o `mkdocs.yml`), execute o comando para instalar as ferramentas essenciais via gerenciador de pacotes do Python:

```bash
pip install -r requirements.txt
```

### 2. Rodando o Servidor de Desenvolvimento
Com as dependências instaladas, inicialize localmente a aplicação com:

```bash
mkdocs serve
```

Pronto! Abra o seu navegador no link que aparecer no terminal (geralmente [http://127.0.0.1:8000/](http://127.0.0.1:8000/)).
Graças ao *Live Reload* nativo do framework, qualquer edição que você realizar e salvar nos arquivos Markdown será automaticamente recarregada no navegador, facilitando a visualização rápida e progressiva!

---

**Última atualização:** Este guia reflete a estrutura atual do projeto. Para verificar campos atualizados, consulte sempre o template `theme/home.html`.



---

## Versão em Inglês (English Version)

O site é bilíngue: a versão em português vive em `docs/` e a versão em inglês em `docs/en/`, com caminhos traduzidos:

| Português | Inglês |
|-----------|--------|
| `/` (`docs/index.md`) | `/en/` (`docs/en/index.md`) |
| `/sobre/` | `/en/about/` |
| `/ResidenciaIA/` | `/en/ai-residency/` |
| `/metodo/` | `/en/method/` |
| `docs/publications/` | `docs/en/publications/` |
| `docs/projects/` | `docs/en/projects/` |
| `docs/capacitacao/` | `docs/en/training/` |
| `docs/treinamentos/` | `docs/en/research-lines/` |

### Regras ao adicionar/editar conteúdo

1. **Todo item novo deve ser criado nos dois idiomas** — o arquivo em `docs/<coleção>/` e o equivalente traduzido em `docs/en/<coleção-en>/` (mesma estrutura de frontmatter).
2. Páginas em inglês declaram `lang: en` no frontmatter. É isso que faz o template renderizar navbar, rodapé e rótulos em inglês.
3. Páginas navegáveis (home, sobre, publicações) declaram `translation:` com a URL da contraparte no outro idioma — é para onde o botão PT/EN da navbar aponta. Ex.: em `docs/sobre/index.md`, `translation: /en/about/`; em `docs/en/about/index.md`, `translation: /sobre/`.
4. As coleções em inglês (`publications_en`, `projects_en`, `capacitacao_en`, `treinamentos_en`) estão configuradas no `mkdocs.yml` com `lang: en`, o que também formata as datas em inglês ("September 2025").
5. Cada template serve os dois idiomas: `sobre.html` atende `/sobre/` e `/en/about/`, `residencia-ia-tic.html` atende `/ResidenciaIA/` e `/en/ai-residency/`, e o mesmo vale para `home.html`, `pesquisas.html` e `publicacao.html`. Textos curtos usam `{{ 'Funding' if en else 'Financiamento' }}`; trechos longos ficam em `{% if en %} ... {% else %} ... {% endif %}`. **Ao editar um texto, edite as duas versões.** As variáveis `lang`, `en`, `home`, `partner_href` e `partner_label` vêm do `main.html`.
6. A equipe (retratos e nomes) fica em `theme/partials/equipe.html`, compartilhada pelas duas versões do Sobre. Para incluir alguém: um retrato quadrado de 240px em `theme/assets/img/retratos/` e uma linha na lista.
7. Projetos, linhas de pesquisa e programas aceitam `summary` (uma linha curta) também em inglês; a Home usa o `summary` quando existe.
8. **Parceiros.** A lista de parceiros do Sobre fica no começo de `theme/sobre.html` (`parceiros`, por grupo). Cada parceiro tem `nome` (e `name` em inglês, se mudar), `url` e `logo` (arquivo em `theme/assets/img/parceiros/`). Sem `logo`, aparece o nome em texto; se o nome for uma sigla, `completo`/`full` vira a dica com o nome por extenso.
9. **Página de um parceiro** (a natureza da parceria): crie `docs/parceiros/<slug>.md` e `docs/en/partners/<slug>.md` com `template: parceiro.html`, `title`, `grupo`, `logo`, `site`, `description` (uma frase sobre a parceria) e `translation:` apontando para a outra versão; o texto vem no corpo, em Markdown. Depois ponha `'pagina': '<slug>'` no parceiro em `theme/sobre.html` (e `'pagina_en'` se o slug em inglês for outro): o logo passa a levar para a página em vez do site externo. Exemplo: `docs/parceiros/sleeping-giants-brasil.md`. Um grupo inteiro pode ter uma página só, com `kicker:` no lugar de `grupo:` (ex.: `docs/parceiros/startups.md` e `docs/parceiros/universidades.md`).
10. **Página Método** (`/metodo/` e `/en/method/`, template `theme/metodo.html`). Conta como o laboratório trabalha a partir do artigo *Developing Professional SE Competencies in an Open Source Research Lab*. Os textos ficam no template, nas duas línguas; os dados dos gráficos (time por área, tamanho dos PRs, refatoração, arquivos por mês e os dois mapas de calor) ficam em listas no começo do arquivo. As ilustrações estão em `theme/assets/img/metodo/` e não têm texto dentro, por isso servem às duas versões. Os quatro mapas conceituais (figuras 8 a 11 do artigo) são gerados por `scripts/mapas_metodo.py`: para mudar um rótulo ou a posição de uma caixa, edite o script e rode `python3 scripts/mapas_metodo.py`, que reescreve os arquivos em `theme/partials/metodo/` (o desenho e a versão em texto de cada mapa, em PT e EN).
