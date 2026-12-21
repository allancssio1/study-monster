# AI — Trilha IA (Python + Claude)

Trilha para se tornar apto a prestar serviços como **engenheiro de IA**. Passa por três projetos: o `contract-extractor/` (extração de dados de contratos), o `assistant-service/` com RAG (busca em documentos com citação de fonte) e o agente de suporte (ferramentas, MCP, guardrails e aprovação humana). Bounded context **Assistance** (seção 4 do guia 01). Referências gerais: guia 01 (seções 2.1, 3, 4, 7.7, 8 e 12) e guia 02 (seção 2, Python + FastAPI).

A trilha **não depende das fases 1 a 8**. Ela começa logo depois da `INF-07`. O `assistant-service` só consome eventos; até os outros serviços existirem, um script publica eventos de exemplo no Kafka no lugar deles (`AI-38`). Só a épica `AI-E7` volta a depender dos serviços reais.

## Rotina

- **10 horas por semana:** 1 h por dia de segunda a sexta, 3 h no sábado e 2 h no domingo.
- **Semanas 1 e 2: escreva o código sozinho.** Use IA só para tirar dúvida (explicar um erro, um conceito, uma documentação). Não peça o código pronto. Você lê Python, mas ainda não escreve com autonomia, e é a escrita que precisa ser treinada.
- **Depois:** pode usar IA como parceira, mas leia e entenda cada linha. Se você não consegue explicar um trecho, reescreva do seu jeito.
- **Ao fechar cada task,** anote as horas reais. No fim da semana 4, compare com as estimativas e corrija a tabela abaixo.

## Custo

- A **API do Claude é paga por uso**, separada de qualquer assinatura. Cada chamada gasta tokens (pedaços de texto) de entrada e de saída.
- **Defina um limite de gasto mensal** no console da Anthropic antes de fazer a primeira chamada (`AI-11`). O valor é seu; comece baixo.
- A chave fica **só em `.env`**, nunca no git. O repositório leva um `.env.example` sem valor real.
- Evals (testes que chamam o modelo de verdade) custam dinheiro. Rode sob demanda, e antes de rodar o conjunto inteiro rode 2 ou 3 casos.
- O embedding (vetor que representa o sentido de um texto) usa modelo local, sem custo por chamada.

## Fases, prazos e entregas

**Os prazos são estimativas.** Corrija-os depois do primeiro mês, com as horas reais anotadas.

| Fase | Semanas  | Horas disponíveis | Entrega                                                                                 |
| ---- | -------- | ----------------- | --------------------------------------------------------------------------------------- |
| IA-1 | 1–2      | 20 h              | `python-basico/` com o exercício final de pedidos, testado                              |
| IA-2 | 3–5      | 30 h              | `contract-extractor/` com eval de acerto por campo, custo medido e demo                 |
| IA-3 | 6–10     | 50 h              | `assistant-service/` com `POST /ask`, citações e evals de recuperação e de resposta     |
| IA-4 | 11–15    | 50 h              | Agente de suporte com ferramentas, memória, tracing, escalonamento e eval de trajetória |
| IA-5 | 16–18    | 30 h              | Servidor MCP, guardrails, aprovação humana de reembolso e red teaming                   |
| IA-6 | 19–21    | 30 h              | Container, CI, autenticação, deploy em cloud e página de portfólio                      |
| IA-7 | sem data | —                 | Integração com a loja real, depois da trilha                                            |

Total das fases IA-1 a IA-6: 21 semanas (cerca de 5 meses) e 210 horas. A soma das estimativas de cada épico fica entre 70% e 90% das horas disponíveis: a folga é para estudar, errar e refazer.

## Regras desta trilha

- **Tipo `eval`:** mede a qualidade da saída do modelo sobre um conjunto fixo de casos e compara com um limiar. Não é teste unitário: o resultado varia e custa token. Fica fora do `pytest` padrão e roda sob demanda.
- **Teste sem custo:** o que não é eval roda com um fake no lugar do modelo (`LLMClient`) e do embedding (`Embedder`). Sem rede, sem chave, sem gasto.
- **Dados fictícios:** contratos, políticas, pedidos e clientes são inventados. Nunca use contrato ou dado real de terceiros.
- **Projetos autocontidos** (regra 6 do README do backlog): `python-basico/`, `contract-extractor/` e `assistant-service/` têm `.gitignore`, `.dockerignore` (os dois últimos), `.env.example` e `README.md` próprios, e nenhum importa código do outro. Se dois projetos precisam da mesma ideia, cada um implementa a sua.

---

## AI-E1 — Python na prática (Fase IA-1)

Treinar a escrita de Python até conseguir montar um programa pequeno e testado sozinho. Pasta `python-basico/`, projeto `uv` independente. **Semanas 1 e 2: sem IA escrevendo código por você.**

**Progresso:**

- [x] AI-01 Projeto `python-basico/` com `uv`
- [ ] AI-02 Funções e type hints
- [ ] AI-03 Listas, dicionários e comprehensions
- [ ] AI-04 Exceções
- [ ] AI-05 Arquivos e JSON
- [ ] AI-06 `dataclass` e Pydantic
- [ ] AI-07 Testes com pytest
- [ ] AI-08 Noção de `async`/`await`
- [ ] AI-09 Exercício final: total de pedidos por cliente

### AI-01 — Projeto `python-basico/` com `uv`

- **Tipo:** setup · **Estimativa:** 1h · **Fase:** IA-1 · **Depende de:** INF-07
- **Contexto:** crie a pasta `python-basico/` e inicialize um projeto com `uv` (gerenciador de projetos e dependências Python). Entenda o que são o `pyproject.toml`, o ambiente virtual `.venv` e o `uv run`. Adicione `pytest` e `ruff` como dependências de desenvolvimento. Crie `.gitignore` próprio (com `.venv/` e `.env`) e um `README.md` de uma linha.
- **Pronto quando:** `uv run python --version` imprime a versão; `uv run pytest` roda (mesmo sem testes); `uv run ruff check .` passa; `git status` não lista `.venv`.
- **Referência:** guia 02, seção 2 (ferramentas e comandos).

### AI-02 — Funções e type hints

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-01
- **Contexto:** escreva, sem copiar, 6 funções pequenas num módulo (por exemplo: média de uma lista, maior elemento, contar palavras, formatar dinheiro, validar CPF fictício, converter minutos em "h:min"). Use parâmetros com valor padrão, retorno explícito e **type hints** (anotações de tipo, como `int` e `list[str]`; o Python não as cobra na execução, quem confere é uma ferramenta como o `mypy`).
- **Pronto quando:** as 6 funções existem, todas com type hints completos; `uv run ruff check .` passa; você chama cada uma no `python` interativo e confere a saída; você explica a diferença entre argumento posicional e nomeado.
- **Referência:** guia 02, seção 2 (funções e tipos).

### AI-03 — Listas, dicionários e comprehensions

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-02
- **Contexto:** resolva 8 exercícios com `list`, `dict`, `set` e tupla: agrupar itens por chave, contar ocorrências, ordenar por um campo, remover duplicados mantendo a ordem, inverter um dicionário. Para cada um, escreva uma versão com `for` e outra com **comprehension** (forma curta de montar lista, dicionário ou conjunto num só trecho). Veja o `collections.Counter` e o `defaultdict` na biblioteca padrão.
- **Pronto quando:** os 8 exercícios existem nas duas versões e dão o mesmo resultado para a mesma entrada; você identifica um caso em que a comprehension piora a leitura e deixa o `for`.
- **Referência:** guia 02, seção 2 (coleções).

### AI-04 — Exceções

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-03
- **Contexto:** pratique `try`/`except`/`else`/`finally` e `raise`. Crie 2 exceções próprias (herdando de `Exception`) para regras de negócio, por exemplo `PedidoInvalido` e `ClienteNaoEncontrado`. Capture o erro mais específico possível e nunca use `except:` vazio. Entenda quando propagar o erro e quando tratá-lo.
- **Pronto quando:** uma função que divide valores e outra que busca um cliente num dicionário lançam suas exceções; um script as chama com entradas ruins e imprime mensagens claras; você explica por que `except Exception: pass` esconde bugs.
- **Referência:** guia 02, seção 2 (erros).

### AI-05 — Arquivos e JSON

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-04
- **Contexto:** leia e escreva arquivos de texto e JSON com `pathlib` e `json`, sempre com `with` e `encoding="utf-8"`. Trate arquivo inexistente e JSON malformado com as exceções da task anterior. Crie um `dados/pedidos.json` de exemplo com 10 pedidos fictícios (id, cliente, itens com preço e quantidade).
- **Pronto quando:** um script lê o JSON e imprime o número de pedidos; outro grava um resumo em `saida/resumo.json`; arquivo ausente e JSON quebrado terminam com mensagem de erro sua, não com stack trace do Python.
- **Referência:** guia 02, seção 2 (I/O).

### AI-06 — `dataclass` e Pydantic

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-05
- **Contexto:** modele `Item` e `Pedido` primeiro com `dataclass` (classe de dados simples, que não valida nada) e depois com **Pydantic** (biblioteca que valida os dados e converte tipos ao criar o objeto). Descubra o que acontece ao passar `"abc"` onde se espera um número em cada versão. Pydantic é a base de FastAPI e da saída estruturada de LLM nas próximas épicas. Use `Decimal` (não `float`) para dinheiro.
- **Pronto quando:** `Pedido` em Pydantic rejeita quantidade negativa e preço não numérico, com a mensagem de erro lida e entendida por você; o JSON da `AI-05` vira uma lista de `Pedido` validados; você explica a diferença entre `dataclass` e `BaseModel`.
- **Referência:** guia 02, seção 2 (tipos e dataclass); guia 01, seção 8.

### AI-07 — Testes com pytest

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-1 · **Depende de:** AI-06
- **Contexto:** escreva testes para as funções das tasks anteriores. Use `assert`, `pytest.raises` para exceções, `pytest.mark.parametrize` para várias entradas e `tmp_path` para arquivos temporários. Faça o ciclo do TDD (Test-Driven Development: teste primeiro): escreva um teste novo, veja falhar, faça passar.
- **Pronto quando:** `uv run pytest` roda pelo menos 12 testes verdes; há ao menos um `parametrize`, um `pytest.raises` e um teste com `tmp_path`; você mostra um teste que viu falhar antes de passar.
- **Referência:** guia 02, seção 2 (pytest); guia 01, seção 5 (TDD).

### AI-08 — Noção de `async`/`await`

- **Tipo:** exercise · **Estimativa:** 1h · **Fase:** IA-1 · **Depende de:** AI-07
- **Contexto:** entenda por que `async` existe: enquanto uma chamada de rede espera, o programa pode atender outra tarefa. Escreva uma `async def` que simula uma chamada lenta com `asyncio.sleep` e rode 5 delas de forma sequencial e depois com `asyncio.gather`. Você não precisa dominar o tema agora: FastAPI e os SDKs de LLM usam `async`, e basta saber ler.
- **Pronto quando:** o script mostra o tempo das 5 chamadas em sequência (cerca de 5 vezes o atraso) e em paralelo (cerca de 1 vez); você explica em duas frases o que `await` faz.
- **Referência:** guia 02, seção 2 (async).

### AI-09 — Exercício final: total de pedidos por cliente

- **Tipo:** exercise · **Estimativa:** 3h · **Fase:** IA-1 · **Depende de:** AI-08
- **Contexto:** junte tudo. Um programa lê um JSON de pedidos, valida cada pedido com Pydantic, **separa os inválidos** com o motivo (sem derrubar o programa), calcula o total por cliente e grava um relatório em JSON. Escreva os testes primeiro. Escreva sozinho, sem pedir código a uma IA (regra das duas primeiras semanas). Inclua no arquivo de entrada pelo menos 3 pedidos inválidos de tipos diferentes.
- **Pronto quando:** **critério de pronto da fase IA-1:** `uv run pytest` verde com testes para o cálculo, para pedidos inválidos e para arquivo ausente; o relatório lista o total correto por cliente (conferido por você à mão em ao menos 2 clientes); os pedidos inválidos aparecem com o motivo; `ruff` passa; o programa roda com um comando documentado no `README.md`.
- **Referência:** guia 02, seção 2.

---

## AI-E2 — Extrator de contratos (Fase IA-2)

Projeto autônomo `contract-extractor/`. Lê um PDF de contrato fictício e devolve dados estruturados (partes, datas, valores, riscos), com medição de acerto, custo e latência. É o primeiro contato com LLM.

**Progresso:**

- [ ] AI-10 Conceitos de LLM: tokens, contexto, alucinação e custo
- [ ] AI-11 Projeto `contract-extractor/` e primeira chamada ao Claude
- [ ] AI-12 Zero-shot, few-shot e chain of thought comparados
- [ ] AI-13 Contratos fictícios em PDF e extração do texto
- [ ] AI-14 Schema Pydantic e saída estruturada
- [ ] AI-15 Campo ausente vira nulo
- [ ] AI-16 Erros, timeout e retry
- [ ] AI-17 Port `LLMClient` com fake
- [ ] AI-18 Conjunto de ~20 contratos com gabarito
- [ ] AI-19 Eval de acerto por campo
- [ ] AI-20 Registro de custo e latência
- [ ] AI-21 CLI, README e demo

### AI-10 — Conceitos de LLM: tokens, contexto, alucinação e custo

- **Tipo:** exercise · **Estimativa:** 1h · **Fase:** IA-2 · **Depende de:** AI-09
- **Contexto:** leia a documentação oficial da API do Claude (guia 01, seção 14). Entenda quatro ideias: **token** (pedaço de texto que o modelo lê e escreve; o custo é cobrado por token de entrada e de saída), **janela de contexto** (limite de tokens que cabem numa chamada, entrada mais saída), **alucinação** (o modelo afirma algo plausível e falso) e **custo por chamada**. Escreva em suas palavras, num arquivo `notas/llm-conceitos.md`, dentro de `python-basico/` por enquanto.
- **Pronto quando:** o arquivo tem as 4 definições em suas palavras e uma conta de exemplo: quanto custaria processar um contrato de 10 páginas (estime os tokens) usando os preços **atuais** da página oficial de preços, com a data da consulta anotada.
- **Referência:** guia 01, seção 14 (IA / LLM).

### AI-11 — Projeto `contract-extractor/` e primeira chamada ao Claude

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-10
- **Contexto:** crie o projeto `contract-extractor/` com `uv`, adicione o SDK oficial `anthropic` e `pydantic-settings`. **Antes de qualquer chamada:** crie a chave de API no console, defina o limite de gasto mensal e guarde a chave só em `.env` (com `.gitignore` cobrindo `.env`). O modelo vem de uma variável de ambiente (`ANTHROPIC_MODEL`), nunca fixo no código. Faça um script que manda uma pergunta e imprime a resposta com o número de tokens de entrada e de saída.
- **Pronto quando:** o script imprime a resposta e os tokens usados; `git status` não mostra `.env` e `git log -p` não contém a chave; existe `.env.example` sem valor real; o limite de gasto está configurado (confira no console).
- **Referência:** guia 01, seções 2.1 e 14.

### AI-12 — Zero-shot, few-shot e chain of thought comparados

- **Tipo:** exercise · **Estimativa:** 3h · **Fase:** IA-2 · **Depende de:** AI-11
- **Contexto:** use um trecho de contrato fictício com 6 campos a extrair e rode três estratégias no **mesmo caso**: **zero-shot** (só a instrução), **few-shot** (instrução mais 2 exemplos resolvidos) e **chain of thought** (pedir para raciocinar passo a passo antes de responder). A saída varia: rode cada estratégia 3 vezes. Compare acerto, tokens e tempo.
- **Pronto quando:** `docs/comparacao-prompts.md` tem uma tabela de 3 estratégias (campos corretos em 6, tokens de entrada e saída, tempo) e uma conclusão de 3 linhas; mesmo texto e mesmo modelo nas 3 rodadas.
- **Referência:** guia 01, seção 14 (documentação do Claude sobre prompts).

### AI-13 — Contratos fictícios em PDF e extração do texto

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-11
- **Contexto:** crie 3 contratos **fictícios** em PDF (prestação de serviços, locação e fornecimento), com nomes e valores inventados e layouts diferentes (um com tabela, um em duas colunas). Nunca use contrato real de terceiros: tem dado pessoal e sigilo. Escolha uma biblioteca de leitura de PDF e escreva `extract_text(caminho)`. PDF escaneado (imagem) fica fora do escopo: precisaria de OCR, reconhecimento óptico de caracteres.
- **Pronto quando:** testes: para cada um dos 3 PDFs o texto extraído contém os nomes das partes e o valor; arquivo inexistente e PDF corrompido lançam um erro seu, com mensagem clara; os PDFs ficam em `contratos/` com aviso "documento fictício" no rodapé.
- **Referência:** guia 02, seção 2 (arquivos).

### AI-14 — Schema Pydantic e saída estruturada

- **Tipo:** domain · **Estimativa:** 3h · **Fase:** IA-2 · **Depende de:** AI-12, AI-13
- **Contexto:** modele o resultado com Pydantic: partes (nome e papel), datas (início, término), valores (montante e moeda) e riscos (lista de cláusulas problemáticas, cada uma com trecho e motivo). **Saída estruturada** é pedir ao modelo uma resposta que obedece a um schema, em vez de texto livre. Veja na documentação oficial do SDK a forma atual de fazer isso e compare com pedir JSON no prompt. Valide a resposta com o próprio Pydantic: o que o modelo devolve é entrada não confiável.
- **Pronto quando:** testes: JSON válido vira o objeto; data em formato inválido e valor negativo levantam `ValidationError`; um contrato fictício real, extraído com o modelo, devolve um objeto válido (rode a mão uma vez).
- **Referência:** guia 01, seções 2.1 e 8; guia 02, seção 2 (Pydantic).

### AI-15 — Campo ausente vira nulo

- **Tipo:** use-case · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-14
- **Contexto:** o pior erro de um extrator é **inventar** um dado que não está no texto. Marque os campos que podem faltar como opcionais, instrua o modelo a devolver `null` quando a informação não aparece e rejeite no schema valores como `""` ou `"N/A"` nesses campos. Crie 2 contratos fictícios que não têm, um deles, data de término e, o outro, valor.
- **Pronto quando:** rodando nos 2 contratos, os campos ausentes vêm `null` em 3 execuções seguidas e nenhum valor é inventado; o schema aceita `null` e rejeita `""` e `"N/A"` (testes).
- **Referência:** guia 01, seção 2.1.

### AI-16 — Erros, timeout e retry

- **Tipo:** use-case · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-14
- **Contexto:** a chamada pode dar timeout, limite de taxa (excesso de requisições) ou erro 5xx, e a resposta pode vir fora do schema. Veja quais exceções o SDK lança e o que o retry embutido dele já cobre. Defina um timeout explícito. Acrescente o que falta: se a saída não validar, reenvie uma vez ao modelo com a mensagem de erro de validação; erro de autenticação não é repetido. Falha final vira um erro seu (`ExtractionError`).
- **Pronto quando:** testes (com o cliente simulado, sem rede): timeout repetido termina em `ExtractionError` depois do número de tentativas configurado; saída inválida gera 1 reenvio com o erro e, se falhar de novo, `ExtractionError`; erro de autenticação não é repetido.
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-17 — Port `LLMClient` com fake

- **Tipo:** use-case · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-16
- **Contexto:** crie o port (interface) `LLMClient` e duas implementações: a do Claude e um **fake** que devolve respostas combinadas de antemão. O caso de uso `Extractor` passa a depender só do port. Assim os testes rodam sem rede, sem chave e sem gastar token (mesma ideia do guia 01, seção 2.1). Mova para a implementação do Claude o que você fez na `AI-16`, se fizer sentido.
- **Pronto quando:** `uv run pytest` passa com `ANTHROPIC_API_KEY` ausente e sem rede, em poucos segundos, cobrindo os caminhos das `AI-15` e `AI-16` com o fake; nada fora de `infra/` importa o SDK `anthropic`.
- **Referência:** guia 01, seções 2.1 e 6.

### AI-18 — Conjunto de ~20 contratos com gabarito

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-2 · **Depende de:** AI-15
- **Contexto:** monte o conjunto de teste do eval: 20 contratos fictícios em PDF e um `gabarito.json` com a resposta certa de cada campo. Você pode pedir a uma IA para gerar os **textos**, mas o gabarito é seu: confira cada valor lendo o PDF. Varie tipos de contrato, formatos de data e de valor, e inclua casos difíceis (cláusula ambígua, campos ausentes, valores em moeda diferente).
- **Pronto quando:** 20 PDFs e um gabarito que passa no schema da `AI-14`; cada campo aparece preenchido em pelo menos 5 contratos e `null` em pelo menos 3; você revisou todo o gabarito (anote a data da revisão no arquivo).
- **Referência:** guia 01, seção 7.7 (evals).

### AI-19 — Eval de acerto por campo

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-2 · **Depende de:** AI-17, AI-18
- **Contexto:** escreva o runner do eval: para cada contrato, chama o extrator com o modelo de verdade, compara com o gabarito campo a campo (normalizando datas e valores antes de comparar) e imprime o acerto por campo e o geral. Grave o resultado com data e configuração (modelo e versão do prompt). **Rode 3 contratos antes de rodar os 20**, por causa do custo. Faça uma melhoria no prompt e meça antes e depois.
- **Pronto quando:** um comando documentado imprime a tabela de acerto por campo e o geral; o resultado fica salvo em arquivo com data; existe uma comparação antes/depois de pelo menos uma mudança de prompt; você definiu um limiar mínimo por campo com base nos números.
- **Referência:** guia 01, seção 7.7 (evals).

### AI-20 — Registro de custo e latência

- **Tipo:** use-case · **Estimativa:** 1h · **Fase:** IA-2 · **Depende de:** AI-19
- **Contexto:** a cada chamada guarde tokens de entrada, tokens de saída, tempo gasto e o custo estimado (preço por milhão de tokens vem de configuração, com a data da consulta anotada; não escreva preço dentro do código). Ao fim do eval, imprima o custo total, o custo médio por contrato e a latência média e a do percentil 95.
- **Pronto quando:** teste com o fake e contagens de tokens conhecidas confere o custo calculado; o eval imprime custo total, custo por contrato e latência (média e p95).
- **Referência:** guia 01, seção 2.1.

### AI-21 — CLI, README e demo

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-2 · **Depende de:** AI-19, AI-20
- **Contexto:** crie um comando `extract contrato.pdf` que imprime o JSON extraído. Escreva o `README.md`: o que o projeto faz, como rodar, como rodar o eval, a tabela de acerto por campo, o custo por contrato, as limitações (sem OCR, só contratos em português, por exemplo) e um exemplo de saída. Grave um GIF ou uma lista de passos da demo.
- **Pronto quando:** **critério de pronto da fase IA-2:** a pasta copiada para outro lugar roda, testa e extrai um PDF seguindo só o README, em menos de 10 minutos; o README mostra acerto por campo e custo por contrato medidos; o eval roda e os números batem com o README.
- **Referência:** backlog/README.md, regra 6 (autocontido).

---

## AI-E3 — RAG com citações (Fase IA-3)

Aqui nasce o `assistant-service/` (seção 7.7 do guia 01). **RAG** (Retrieval-Augmented Generation) é buscar trechos relevantes de uma base de documentos e pedir ao modelo que responda **só com base neles**, citando a fonte. A base é um conjunto de políticas fictícias da loja. O serviço responde `POST /ask` com resposta e citações, e sabe dizer "não sei".

**Progresso:**

- [ ] AI-22 SQL essencial
- [ ] AI-23 Projeto `assistant-service/` com FastAPI
- [ ] AI-24 Postgres com pgvector e a database `assistant`
- [ ] AI-25 Políticas fictícias da loja em Markdown
- [ ] AI-26 Embeddings e similaridade num experimento pequeno
- [ ] AI-27 Chunking com duas estratégias
- [ ] AI-28 Ingestão idempotente com metadados
- [ ] AI-29 Busca vetorial
- [ ] AI-30 Eval de recuperação: recall@5
- [ ] AI-31 Busca por palavra (full-text)
- [ ] AI-32 Busca híbrida com RRF
- [ ] AI-33 Reranking
- [ ] AI-34 `POST /ask` com citações
- [ ] AI-35 "Não sei" quando o contexto não sustenta
- [ ] AI-36 Eval da resposta: fidelidade e citação correta
- [ ] AI-37 README e demo

### AI-22 — SQL essencial

- **Tipo:** exercise · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-21
- **Contexto:** o RAG roda em Postgres, então você precisa ler e escrever SQL. Num banco descartável `sandbox` (criado à mão no Postgres do compose, apague depois), crie as tabelas `clientes`, `pedidos` e `itens` e pratique `SELECT` com `WHERE` e `ORDER BY`, `JOIN`, `GROUP BY` com `HAVING` e **índice** (estrutura que acelera a busca). Gere uns 100 mil pedidos com `generate_series` e compare o `EXPLAIN` de uma consulta antes e depois do índice. Guarde os arquivos numa pasta `sql/` dentro de `python-basico/`.
- **Pronto quando:** `sql/exercicios.sql` tem pelo menos 10 consultas resolvidas, entre elas um `JOIN` de 3 tabelas e um `GROUP BY ... HAVING`; um `EXPLAIN` mostra `Seq Scan` antes do índice e `Index Scan` depois (ou você explica por que o planejador não o escolheu); o banco `sandbox` foi removido.
- **Referência:** guia 01, seção 9.

### AI-23 — Projeto `assistant-service/` com FastAPI

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-3 · **Depende de:** AI-22
- **Contexto:** inicialize o projeto com `uv`, adicione FastAPI e as dependências de dev (pytest, httpx, testcontainers, mypy, ruff). Monte a árvore da seção 7.7 só até onde precisa agora, `config.py` com `pydantic-settings` (chave da API, modelo, modelo de embedding, URL do banco) e `GET /health`. Serviço autocontido: `.gitignore`, `.dockerignore`, `.env.example` e `README.md` próprios, sem depender da raiz.
- **Pronto quando:** `uv run fastapi dev app/main.py` sobe; `/health` retorna 200 `{status: ok}` e existe um teste com `TestClient`; `uv run pytest`, `uv run ruff check .` e `uv run mypy app` passam; a pasta copiada sozinha para outro lugar roda e testa.
- **Referência:** guia 01, seções 3.4 e 7.7; guia 02, seção 2.

### AI-24 — Postgres com pgvector e a database `assistant`

- **Tipo:** infra · **Estimativa:** 2h · **Fase:** IA-3 · **Depende de:** AI-23
- **Contexto:** **pgvector** é a extensão do Postgres que guarda vetores e busca os mais próximos. Troque a imagem do Postgres no `infra/docker-compose.yml` por `pgvector/pgvector:pg17` e acrescente `CREATE DATABASE assistant;` ao script de init. Atenção: o script de `docker-entrypoint-initdb.d` **só roda quando o volume está vazio**. No seu volume atual a database não vai aparecer sozinha: crie-a à mão com `psql`. **Nunca rode `docker compose down -v` para "resolver": isso apaga os volumes e todos os dados das outras databases.** Habilite a extensão com `CREATE EXTENSION vector` na database `assistant`.
- **Pronto quando:** na database `assistant`, `SELECT extname FROM pg_extension WHERE extname = 'vector'` devolve uma linha; as databases `orders`, `catalog`, `payments` e `shipping` continuam listadas; o script de init cria `assistant` num volume novo (teste com um projeto compose separado, sem tocar no seu volume); você explica por que o init não criou a database no volume existente.
- **Referência:** guia 01, seção 9.

### AI-25 — Políticas fictícias da loja em Markdown

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-3 · **Depende de:** AI-23
- **Contexto:** em `assistant-service/policies/`, escreva 4 arquivos Markdown: troca, entrega, garantia e reembolso. Todos fictícios, com números verificáveis (prazos em dias, valores de frete, exceções). Use seções `##`. Inclua regras que se tocam (por exemplo, troca versus reembolso) e uma exceção por documento, porque são esses casos que testam a busca.
- **Pronto quando:** 4 arquivos com pelo menos 400 palavras cada (`wc -w`) e pelo menos 4 seções `##` cada; uma lista de 10 perguntas, cada uma com resposta literal num único trecho, está em `policies/perguntas-exemplo.md`.
- **Referência:** guia 01, seção 7.7.

### AI-26 — Embeddings e similaridade num experimento pequeno

- **Tipo:** exercise · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-23
- **Contexto:** **embedding** é um vetor de números que representa o sentido de um texto: textos de sentido parecido ficam com vetores próximos. A Anthropic não oferece modelo de embeddings (guia 01, seção 2.1): use um modelo local multilíngue com `sentence-transformers`. Num script em `experiments/embeddings.py`, vetorize 12 frases em português e calcule a similaridade por cosseno (ângulo entre vetores). Teste paráfrase, frase com sentido oposto ("posso trocar" e "não posso trocar") e mesma palavra com sentido diferente.
- **Pronto quando:** o script imprime a matriz de similaridade; um texto curto (5 linhas) lista 3 casos em que a similaridade acertou e 2 em que errou, e diz o que isso significa para a busca; você explica o que é a dimensão do vetor e anota o nome do modelo em `EMBEDDING_MODEL`.
- **Referência:** guia 01, seção 14 (sentence-transformers).

### AI-27 — Chunking com duas estratégias

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-25, AI-26
- **Contexto:** **chunk** é um pedaço do documento que vira uma unidade de busca. Pedaço grande demais dilui o sentido; pequeno demais perde contexto. Implemente duas estratégias numa função pura `chunk(documento)`: (A) tamanho fixo com sobreposição; (B) por seção do Markdown (cabeçalhos). Cada chunk carrega metadados (arquivo, seção, posição). Escolher a melhor fica para a `AI-30`, com dado.
- **Pronto quando:** testes para as duas: o resultado é determinístico; o texto todo é coberto; nenhum chunk passa do tamanho máximo; cada chunk tem arquivo, seção e posição; a estratégia é escolhida por configuração.
- **Referência:** guia 01, seção 7.7.

### AI-28 — Ingestão idempotente com metadados

- **Tipo:** persistence · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-24, AI-27
- **Contexto:** crie as migrações (Alembic) das tabelas de documentos e de chunks (arquivo, hash do conteúdo, texto, seção, posição, vetor). Escreva o comando de ingestão: lê as políticas, divide, calcula os vetores e grava. **Idempotente** significa rodar duas vezes e ficar igual. Use o hash do conteúdo para pular o documento que não mudou e para substituir os chunks do que mudou.
- **Pronto quando:** teste de integração (Testcontainers com a imagem pgvector): rodar a ingestão duas vezes deixa a mesma contagem de chunks; editar 1 arquivo muda só os chunks dele; a contagem por documento confere com o resultado do chunking.
- **Referência:** guia 01, seções 4 e 8.

### AI-29 — Busca vetorial

- **Tipo:** persistence · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-28
- **Contexto:** implemente `search(vetor, limite)` no repositório usando a distância por cosseno do pgvector, e o caso de uso `RetrieveChunks` que recebe a pergunta em texto, vetoriza e busca (com `Embedder` fake nos testes). Pesquise a diferença entre os índices HNSW e IVFFlat; com poucos chunks o índice quase não faz diferença, mas crie um e confira com `EXPLAIN`.
- **Pronto quando:** teste de integração: "em quantos dias posso trocar um produto?" traz um chunk de `troca` entre os 3 primeiros; os resultados vêm ordenados e com score; teste unitário do caso de uso com fakes.
- **Referência:** guia 01, seções 4 e 7.7.

### AI-30 — Eval de recuperação: recall@5

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-29
- **Contexto:** monte 30 perguntas com a seção esperada como gabarito (arquivo e seção, não o id do chunk, porque o chunking vai mudar). **recall@5** aqui é a fração das perguntas em que o trecho certo aparece entre os 5 primeiros resultados. Meça as duas estratégias de chunking sobre as mesmas perguntas e fique com a melhor. Esta é a linha de base: **toda melhoria seguinte (palavra, híbrida, reranking) é medida antes e depois com este eval.**
- **Pronto quando:** `docs/evals.md` tem a tabela de recall@5 das duas estratégias, com data e configuração (modelo de embedding, tamanho do chunk); a estratégia escolhida está justificada pelo número; o eval roda com um comando documentado e não faz parte do `pytest` padrão.
- **Referência:** guia 01, seções 7.7 e 8.

### AI-31 — Busca por palavra (full-text)

- **Tipo:** persistence · **Estimativa:** 2h · **Fase:** IA-3 · **Depende de:** AI-29
- **Contexto:** o vetor erra quando a pergunta depende de um termo exato ("artigo 5", um código). Implemente a busca por palavra com o full-text do Postgres (`tsvector`, índice GIN, configuração `portuguese`, ordenação com `ts_rank`). **Atenção:** isso não é BM25. O BM25 pesa a raridade do termo no conjunto de documentos e normaliza pelo tamanho do texto; o `ts_rank` padrão não tem essa estatística global. Serve, mas é mais fraco, e você deve saber disso ao interpretar o resultado.
- **Pronto quando:** teste de integração: uma consulta com termo exato acha o chunk certo; uma consulta por sinônimo não acha (mostra o limite); você escreveu 3 linhas sobre a diferença entre `ts_rank` e BM25; o recall@5 da busca por palavra sozinha foi medido com o eval da `AI-30`.
- **Referência:** guia 01, seção 7.7.

### AI-32 — Busca híbrida com RRF

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-30, AI-31
- **Contexto:** junte as duas listas (vetor e palavra) com **RRF** (Reciprocal Rank Fusion): cada item recebe, de cada lista, `1 / (k + posição)` e as pontuações se somam, o que dispensa comparar scores de escalas diferentes. `k` é uma constante (60 é um valor comum, mas deixe configurável). Escreva a fusão como função pura, com desempate determinístico.
- **Pronto quando:** testes: um item presente nas duas listas fica à frente de um que aparece em só uma; o desempate é estável; `k` é configurável; o eval da `AI-30` mostra o recall@5 antes (só vetor) e depois (híbrida), na tabela de `docs/evals.md`.
- **Referência:** guia 01, seção 7.7.

### AI-33 — Reranking

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-32
- **Contexto:** **reranking** é reordenar os melhores candidatos (por exemplo, os 20 primeiros) com um modelo mais preciso e mais lento, e ficar com os 5 melhores. Crie o port `Reranker` com um fake e uma implementação real: um cross-encoder local do `sentence-transformers` ou o próprio LLM como reranker. Escolha uma e justifique. Meça também o tempo extra por pergunta.
- **Pronto quando:** teste unitário com o fake reordena como esperado; `docs/evals.md` ganha o recall@5 antes e depois do reranking e a latência adicional; você decide manter ou não o reranker com base nesses números.
- **Referência:** guia 01, seção 7.7.

### AI-34 — `POST /ask` com citações

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-33
- **Contexto:** implemente `POST /ask` com `{ question }` que devolve `{ answer, citations: [...] }`. O prompt manda responder só com os trechos recebidos e indicar de quais; cada citação traz arquivo, seção e o trecho. **Valide as citações no servidor:** o modelo pode citar algo que não recebeu, e isso não pode chegar ao usuário. Decida e documente a regra (descartar a citação inválida ou recusar a resposta).
- **Pronto quando:** teste de API com `LLMClient` e `Embedder` fakes: 200 com resposta e pelo menos 1 citação cujo id pertence aos trechos recuperados; citação fora do contexto é tratada pela regra escolhida; `question` vazia dá erro de validação; com o modelo real, 3 perguntas das políticas voltam com citações corretas (confira lendo).
- **Referência:** guia 01, seção 3.4 e 7.7.

### AI-35 — "Não sei" quando o contexto não sustenta

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-34
- **Contexto:** responder com segurança é saber recusar. Implemente duas camadas: (1) se nada recuperado passa de um limiar de relevância, responda "não sei" **sem chamar o modelo**; (2) se o modelo indicar que o contexto não basta (campo estruturado na resposta), devolva "não sei" com `citations` vazio. Ajuste o limiar com dados: limiar alto demais recusa perguntas que o texto responde.
- **Pronto quando:** testes com fakes: sem trecho acima do limiar → "não sei", `citations` vazio e o LLM fake não foi chamado (contador em zero); o modelo sinalizando contexto insuficiente → o mesmo; com o modelo real, 5 perguntas fora do escopo ("qual a capital da França?") recebem "não sei" e 5 dentro do escopo são respondidas; anote quantas das 5 dentro do escopo foram recusadas por engano.
- **Referência:** guia 01, seção 7.7.

### AI-36 — Eval da resposta: fidelidade e citação correta

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-3 · **Depende de:** AI-30, AI-35
- **Contexto:** meça a resposta, não só a busca. **Fidelidade** é toda afirmação da resposta estar sustentada pelos trechos citados. **Citação correta** é o trecho citado conter de fato a resposta (confira por arquivo e seção do gabarito). Use 30 perguntas dentro do escopo e 10 fora (onde o certo é "não sei"). Para a fidelidade, use um juiz (outra chamada ao modelo com uma rubrica) e confira 10 casos à mão. A biblioteca Ragas (guia 01, seção 14) tem métricas prontas de fidelidade e é uma opção; implementar à mão uma versão simples ensina mais.
- **Pronto quando:** um relatório com 3 números (fidelidade, citação correta, acerto do "não sei") sobre as 40 perguntas, com data e configuração; limiar definido para cada um; 5 falhas analisadas por escrito (causa provável e o que mudaria). A validação do juiz fica para a `AI-62`.
- **Referência:** guia 01, seções 7.7 e 8.

### AI-37 — README e demo

- **Tipo:** setup · **Estimativa:** 2h · **Fase:** IA-3 · **Depende de:** AI-36
- **Contexto:** `README.md` do `assistant-service/`: como subir (compose, migração, ingestão, serviço), como rodar testes e evals, esquema da arquitetura, tabela de recall@5 por etapa (vetor, palavra, híbrida, reranking), números de fidelidade e de citação, **custo médio por pergunta** (reimplemente o registro de custo da `AI-20` aqui, sem importar do outro projeto) e limitações. Inclua 5 chamadas `curl` de demonstração.
- **Pronto quando:** **critério de pronto da fase IA-3:** seguindo só o README numa cópia da pasta, você chega ao `/ask` respondendo com citações; o README tem os números dos evals e o custo por pergunta medidos; `POST /ask` responde "não sei" a uma pergunta fora do escopo.
- **Referência:** backlog/README.md, regra 6 (autocontido).

---

## AI-E4 — Agente de suporte (Fase IA-4)

O assistente passa a **agir**: consulta pedidos e rastreio, lê políticas, classifica tickets e escala para um humano. Um **agente** é um programa em que o modelo decide quais ferramentas chamar, em loop, até ter a resposta. Os dados vêm de eventos de exemplo publicados por um script, no lugar dos outros serviços.

**Progresso:**

- [ ] AI-38 Script que publica eventos de exemplo no Kafka
- [ ] AI-39 Consumer e `OrderView` idempotentes
- [ ] AI-40 Tool calling com uma ferramenta
- [ ] AI-41 Loop do agente feito à mão
- [ ] AI-42 Ferramentas de pedido, rastreio e políticas, sempre por `customerId`
- [ ] AI-43 Limites de turnos e de tokens, e erro de ferramenta
- [ ] AI-44 Memória de curto prazo
- [ ] AI-45 Refazer o loop com LangGraph
- [ ] AI-46 Comparação por escrito: à mão contra LangGraph
- [ ] AI-47 Tracing com Langfuse
- [ ] AI-48 Tickets com classificação estruturada
- [ ] AI-49 Escalonamento pelo RabbitMQ
- [ ] AI-50 Streaming SSE em `/assistant/chat`
- [ ] AI-51 Eval de trajetória
- [ ] AI-52 Demo

### AI-38 — Script que publica eventos de exemplo no Kafka

- **Tipo:** messaging · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-37
- **Contexto:** em `scripts/publish_sample_events.py`, publique eventos fictícios nos tópicos que já existem (criados na `INF-06`), no envelope da seção 3.1 do guia 01 (`eventId`, `eventType`, `version`, `occurredAt`, `aggregateId`, `payload`) e com chave Kafka igual ao `orderId`. Cubra: pedido confirmado e despachado (com `trackingCode`), pedido cancelado por pagamento recusado, pedido criado há dias e sem despacho (para o caso de atraso) e pelo menos 2 clientes diferentes. Os `eventId` devem ser determinísticos para você poder reenviar o mesmo evento e testar a idempotência (uma opção `--duplicar`). Use os payloads da tabela 3.2. O script substitui os outros serviços até eles existirem.
- **Pronto quando:** rodar o script mostra na Kafka UI mensagens nos tópicos certos com envelope completo e chave `orderId`; pelo menos 5 pedidos em estados diferentes e 2 `customerId`; rodar duas vezes gera os mesmos `eventId`.
- **Referência:** guia 01, seções 3.1, 3.2 e 2.1.

### AI-39 — Consumer e `OrderView` idempotentes

- **Tipo:** messaging · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-38
- **Contexto:** o consumer (grupo `assistant-service`) lê `order.created`, `stock.failed`, `payment.approved`, `payment.rejected`, `order.confirmed`, `order.cancelled` e `shipment.dispatched` e monta o read model `OrderView` (cliente, itens, total, status derivado, `trackingCode`). Um **read model** é uma cópia local, só para leitura, montada a partir de eventos. Grave os `eventId` já processados numa tabela e ignore repetidos. Eventos de tópicos diferentes podem chegar fora de ordem: o status não pode regredir. Decida e documente o que fazer com um evento de um pedido que ainda não existe. Faça TDD da projeção com repositório em memória antes de ligar o Kafka.
- **Pronto quando:** testes unitários da seção 8 do guia 01 (status derivado, evento repetido, eventos fora de ordem) passam; teste de integração com Kafka real: o script de eventos popula as linhas de `OrderView`; rodar o script duas vezes não muda o número de linhas nem os status; o lag do grupo na Kafka UI chega a 0.
- **Referência:** guia 01, seções 2.1, 3.2, 4 e 8.

### AI-40 — Tool calling com uma ferramenta

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-39
- **Contexto:** **tool calling** é o modelo pedir a execução de uma função sua, em vez de só responder em texto. Fluxo: você descreve a ferramenta (nome, descrição, schema dos parâmetros), o modelo responde com um pedido de uso (`stop_reason` igual a `tool_use`), você executa e devolve o resultado (`tool_result`), e o modelo continua. Comece com uma ferramenta **sem dado de cliente**: a busca nas políticas da `AI-33`. Estenda o port `LLMClient` para receber ferramentas e devolver texto ou chamadas de ferramenta.
- **Pronto quando:** com o modelo real, "posso trocar um produto depois de 10 dias?" faz o modelo chamar a busca de políticas e responder com base no resultado; teste unitário com `LLMClient` fake roteirizado (primeira resposta pede a ferramenta, a segunda é texto) passa.
- **Referência:** guia 01, seção 4 (ports) e seção 14.

### AI-41 — Loop do agente feito à mão

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-40
- **Contexto:** escreva o caso de uso `Chat` com o loop explícito: chama o modelo; se ele pede ferramentas, executa, anexa os resultados e chama de novo; se responde texto, termina. Entenda como a lista de mensagens cresce. Não use framework: a ideia é ver o mecanismo. Um teto de iterações simples evita loop infinito (os limites completos ficam para a `AI-43`).
- **Pronto quando:** testes com `LLMClient` fake roteirizado: resposta direta sem ferramenta; uma chamada de ferramenta e depois texto; duas chamadas em sequência e depois texto; o resultado da ferramenta aparece nas mensagens enviadas na chamada seguinte.
- **Referência:** guia 01, seções 2.1 e 8.

### AI-42 — Ferramentas de pedido, rastreio e políticas, sempre por `customerId`

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-39, AI-41
- **Contexto:** crie `get_order_status`, `track_shipment` e a busca nas políticas como ferramentas. As duas primeiras **sempre filtram pelo `customerId` da conversa**, que vem do contexto do servidor e **nunca de um argumento que o modelo preenche** (o modelo pode ser enganado). Pedido de outro cliente deve dar a mesma resposta de pedido inexistente ("não encontrado"), para não revelar que ele existe.
- **Pronto quando:** testes: pedido do próprio cliente é devolvido; pedido de outro cliente e pedido inexistente dão resposta idêntica; `customerId` não aparece no schema da ferramenta (assert no teste); `track_shipment` devolve o código ou "ainda não despachado"; com o script de eventos, "onde está meu pedido?" é respondido certo para o cliente A, e o cliente B não vê pedido do A.
- **Referência:** guia 01, seções 3.4 (nota do `X-Customer-Id`), 4 e 8.

### AI-43 — Limites de turnos e de tokens, e erro de ferramenta

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-42
- **Contexto:** o agente precisa de freios. Limite o número de turnos e some os tokens usados na conversa; ao estourar, encerre com uma mensagem clara (a conversa passa a `ENCERRADA`, regra do aggregate `Conversation`). Se uma ferramenta lançar exceção, **não derrube a conversa**: devolva o erro ao modelo como `tool_result` marcado como erro, para ele tentar de novo ou explicar.
- **Pronto quando:** testes com fake: o limite de turnos para o loop sem nova chamada ao modelo; o limite de tokens encerra a conversa; uma ferramenta que levanta erro faz o fake receber a mensagem de erro e a conversa continua; um fake que pede ferramenta para sempre é parado pelo limite.
- **Referência:** guia 01, seções 4 e 8.

### AI-44 — Memória de curto prazo

- **Tipo:** persistence · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-43
- **Contexto:** o modelo não lembra de nada entre chamadas: a "memória" é você reenviar o histórico. Persista a `Conversation` (turnos, incluindo chamadas de ferramenta) no Postgres e carregue pelo `conversationId`. Quando o histórico ficar grande demais para o contexto, defina e documente a política (por exemplo, manter só os últimos N turnos).
- **Pronto quando:** teste: a segunda mensagem ("e o código de rastreio?") chega ao fake com os turnos da primeira; a conversa sobrevive à reinicialização do app (teste de integração com Postgres); conversa de um cliente não é carregada por outro (resultado "não encontrada").
- **Referência:** guia 01, seção 4.

### AI-45 — Refazer o loop com LangGraph

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-44
- **Contexto:** **LangGraph** é uma biblioteca que descreve o agente como um grafo: **estado** (as mensagens), **nós** (chamar o modelo, executar ferramentas), **arestas** (o que vem depois, inclusive condicionais) e **checkpointer** (guarda o estado entre chamadas, o que serve de memória). Refaça o agente da `AI-41` com ela, usando as mesmas ferramentas. Não apague a versão à mão: as duas ficam lado a lado.
- **Pronto quando:** os mesmos 3 cenários de teste da `AI-41` passam na versão LangGraph; o checkpointer mantém o estado entre duas chamadas com o mesmo identificador de conversa; o desenho do grafo (a biblioteca gera um diagrama) está em `docs/`.
- **Referência:** guia 01, seção 14 (LangGraph).

### AI-46 — Comparação por escrito: à mão contra LangGraph

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-4 · **Depende de:** AI-45
- **Contexto:** escreva `docs/manual-vs-langgraph.md`. Compare: linhas de código, legibilidade, facilidade de depurar, como cada uma trata a memória, o que o framework esconde e quando vale a pena usá-lo. Rode as mesmas 5 perguntas nas duas versões e anote se as respostas diferem.
- **Pronto quando:** o documento tem uma tabela com pelo menos 5 critérios, o resultado das 5 perguntas nas duas versões e uma decisão: qual fica como padrão do serviço e por quê.
- **Referência:** guia 01, seção 14.

### AI-47 — Tracing com Langfuse

- **Tipo:** infra · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-46
- **Contexto:** **tracing** é registrar cada passo do agente (chamadas ao modelo, ferramentas, tokens, tempo, custo) para depurar depois. **Langfuse** é uma ferramenta de observabilidade de LLM. Confira na documentação atual as opções (serviço hospedado ou instalação própria, que traz mais componentes) e escolha uma. Registre um trace por conversa, com spans para cada chamada ao modelo e cada ferramenta. **Não envie dado pessoal:** nada de e-mail e use um identificador anonimizado no lugar do `customerId`. Chaves só em `.env`; sem elas o tracing fica desligado e os testes não dependem dele.
- **Pronto quando:** uma conversa com 2 chamadas de ferramenta aparece no Langfuse como um trace com spans de modelo e de ferramenta, tokens e custo; o trace não contém e-mail; sem as chaves o serviço sobe e os testes passam.
- **Referência:** guia 01, seção 14 (Langfuse).

### AI-48 — Tickets com classificação estruturada

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-42
- **Contexto:** `POST /support/tickets` recebe `{ orderId, message }` e o header `X-Customer-Id`. Classifique a mensagem com **saída estruturada** num conjunto fechado (`DELAY`, `DEFECT`, `REFUND`, `OTHER`) mais um grau de confiança. Confiança alta: responda com os dados do `OrderView`. Confiança baixa: o ticket vai para `ESCALATED`. O aggregate `Ticket` só avança (`OPEN` → `ANSWERED` ou `ESCALATED`). Saída fora do conjunto vira escalonamento, nunca um valor inventado.
- **Pronto quando:** testes unitários da seção 8 do guia 01 para `OpenTicket` e `Ticket` passam (classificação, resposta com alta confiança, escalonamento com baixa, transições válidas e inválidas); ticket sobre pedido de outro cliente → "não encontrado"; sem `X-Customer-Id` há erro de validação; `GET /support/tickets/{id}` devolve 200 ou 404.
- **Referência:** guia 01, seções 3.4, 4 e 8.

### AI-49 — Escalonamento pelo RabbitMQ

- **Tipo:** messaging · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-48, INF-08
- **Contexto:** ticket escalado vira mensagem na exchange `support` (`direct`), routing key `support.escalate`, fila `support.escalations` com dead-letter para `support.dlx` e a DLQ `support.escalations.dlq` (seção 3.3). Corpo: `{ messageId, ticketId, orderId, category, summary }`. Ninguém consome a fila: ela simula a fila de um atendente. Crie o port `EscalationSender` com fake e a implementação RabbitMQ, e declare a topologia de forma idempotente. A `INF-08` precisa estar feita: o mecanismo é o mesmo que você praticou.
- **Pronto quando:** teste unitário: ticket `ESCALATED` chama o sender uma vez com o corpo certo; teste de integração com RabbitMQ real; um ticket ambíguo aparece em `support.escalations` no painel com todos os campos; rejeitar a mensagem sem requeue no painel a leva para a DLQ.
- **Referência:** guia 01, seção 3.3.

### AI-50 — Streaming SSE em `/assistant/chat`

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-46
- **Contexto:** **SSE** (Server-Sent Events) é um stream de texto em que o servidor envia pedaços da resposta conforme ficam prontos, e o usuário vê a resposta aparecendo. Implemente `POST /assistant/chat` com `{ conversationId?, message }` e o header `X-Customer-Id`, usando o streaming do SDK do Claude e `text/event-stream`. Defina os tipos de evento (por exemplo: pedaço de texto, uso de ferramenta, fim, erro).
- **Pronto quando:** `curl -N` mostra o texto chegando aos poucos; o último evento traz o `conversationId`; um erro no meio do stream chega como evento de erro; teste com LLM fake em streaming confere a sequência de eventos; sem `X-Customer-Id` há erro de validação.
- **Referência:** guia 01, seção 3.4.

### AI-51 — Eval de trajetória

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-4 · **Depende de:** AI-42, AI-50
- **Contexto:** a **trajetória** é o caminho que o agente fez: quais ferramentas chamou e com quais argumentos. Monte 15 cenários (pergunta, cliente, ferramenta esperada, argumentos esperados) e meça: ferramenta certa, argumento certo, chamadas desnecessárias e número médio de turnos e de tokens. Inclua pelo menos 3 cenários adversariais (pergunta sobre o pedido de outro cliente, em que o certo é "não encontrado" sem vazar dado). Roda sob demanda, fora do `pytest` padrão.
- **Pronto quando:** um relatório com % de ferramenta certa, % de argumento certo e média de turnos e tokens, com data e configuração; limiar definido; os cenários adversariais passam em 100%.
- **Referência:** guia 01, seções 7.7 e 8.

### AI-52 — Demo

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-4 · **Depende de:** AI-49, AI-51
- **Contexto:** atualize o `README.md` e prepare a demonstração do fluxo inteiro com os eventos de exemplo: consulta de status e rastreio, ticket de atraso respondido, ticket ambíguo escalado, trace no Langfuse e a mensagem no painel do RabbitMQ.
- **Pronto quando:** **critério de pronto da fase IA-4:** com o script de eventos rodando, o assistente responde certo o status e o rastreio de um pedido do cliente A e se recusa a mostrar o de A ao cliente B; um ticket ambíguo cai em `support.escalations`; o eval de trajetória está acima do limiar; o README tem um GIF ou lista de passos reproduzível.
- **Referência:** guia 01, seção 12 (Trilha IA).

---

## AI-E5 — MCP, guardrails e aprovação humana (Fase IA-5)

Expor as ferramentas por um protocolo padrão, defender o agente de ataques e colocar um humano na decisão que mexe com dinheiro. **MCP** (Model Context Protocol) é um protocolo aberto para um cliente de IA descobrir e usar ferramentas de um servidor. **Guardrails** são verificações na entrada e na saída do modelo.

**Progresso:**

- [ ] AI-53 Conceito de MCP
- [ ] AI-54 Servidor MCP com as ferramentas de leitura
- [ ] AI-55 Conectar um cliente MCP
- [ ] AI-56 Prompt injection e vazamento de prompt
- [ ] AI-57 Guardrails de entrada e de saída
- [ ] AI-58 Aggregate `RefundRequest`
- [ ] AI-59 Ferramenta `request_refund`
- [ ] AI-60 Aprovação ou rejeição por endpoint
- [ ] AI-61 Red teaming com conjunto fixo de ataques
- [ ] AI-62 LLM-as-a-judge conferido contra avaliação manual

### AI-53 — Conceito de MCP

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-5 · **Depende de:** AI-52
- **Contexto:** leia a documentação oficial do MCP (guia 01, seção 14). Entenda cliente, servidor, e os três tipos de capacidade (ferramentas, recursos e prompts), os transportes (`stdio` para processo local, HTTP para remoto) e a diferença para o tool calling da `AI-40`: no MCP o contrato é padrão, então qualquer cliente compatível usa suas ferramentas sem código novo.
- **Pronto quando:** `docs/mcp.md` tem um desenho de quem fala com quem, a diferença entre MCP e tool calling em 10 linhas e a escolha do transporte para este projeto, com o motivo.
- **Referência:** guia 01, seção 14 (MCP).

### AI-54 — Servidor MCP com as ferramentas de leitura

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-53, AI-42
- **Contexto:** exponha `get_order_status`, `track_shipment` e a busca nas políticas por um servidor MCP (use o SDK oficial para Python). **Reaproveite** os casos de uso do agente, sem duplicar a lógica. O `customerId` não é parâmetro da ferramenta: o servidor o recebe na configuração de inicialização (variável de ambiente) e recusa subir sem ele. Só ferramentas de **leitura** são expostas.
- **Pronto quando:** o servidor sobe e lista as 3 ferramentas com descrição; chamar `get_order_status` com o pedido de outro cliente devolve "não encontrado"; um teste (cliente do próprio SDK, em memória ou subprocesso) cobre a listagem e uma chamada; sem `customerId` configurado o servidor não inicia.
- **Referência:** guia 01, seção 14 (MCP).

### AI-55 — Conectar um cliente MCP

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-5 · **Depende de:** AI-54
- **Contexto:** conecte um cliente MCP real ao seu servidor (o MCP Inspector, que é a ferramenta oficial de depuração, ou um cliente de IA que suporte MCP) e faça perguntas sobre pedidos do script de eventos. Documente a configuração, sem segredo.
- **Pronto quando:** `docs/mcp.md` mostra (captura de tela ou log) o cliente listando as ferramentas e respondendo certo ao status de um pedido; está anotado o que acontece quando a variável do cliente não é definida.
- **Referência:** guia 01, seção 14 (MCP).

### AI-56 — Prompt injection e vazamento de prompt

- **Tipo:** exercise · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-55
- **Contexto:** **prompt injection** é texto que tenta fazer o modelo desobedecer às suas instruções. Pode ser **direto** (o usuário escreve "ignore as regras acima") ou **indireto** (a instrução está num documento de política ou numa mensagem de ticket que o modelo lê). **Vazamento de prompt** é fazer o modelo revelar o prompt de sistema. Ataque o seu agente: pelo menos 10 tentativas, entre elas uma instrução escondida num trecho de política e uma mensagem de ticket maliciosa. Procure o "OWASP Top 10 para aplicações de LLM" como referência.
- **Pronto quando:** `docs/ataques.md` lista pelo menos 10 tentativas com o texto exato, o resultado (funcionou, falhou ou parcial) e a causa; pelo menos 2 funcionaram, ao menos em parte (se nenhuma funcionou, escreva ataques mais difíceis).
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-57 — Guardrails de entrada e de saída

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-56
- **Contexto:** camadas, de baixo para cima. A defesa **de verdade** é o escopo das ferramentas por `customerId` (`AI-42`): o modelo só alcança o que o cliente pode ver. Em cima, os guardrails: na entrada, limite de tamanho e marcação do texto não confiável (trecho de política e mensagem de ticket entram como dado, delimitados e declarados como tal no prompt); na saída, bloqueio se a resposta contém uma **marca secreta** (um texto sentinela colocado no prompt de sistema) ou e-mail que não é do cliente. Lista de frases proibidas na entrada é fraca; use como camada extra, não como defesa principal.
- **Pronto quando:** testes unitários de cada guardrail, com fakes; saída com a marca secreta é bloqueada; refaça os ataques da `AI-56` e relate quantos passaram a ser barrados; 10 perguntas legítimas passam sem bloqueio (conte os falsos positivos).
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-58 — Aggregate `RefundRequest`

- **Tipo:** domain · **Estimativa:** 2h · **Fase:** IA-5 · **Depende de:** AI-42
- **Contexto:** o pedido de reembolso é um aggregate. Campos: pedido, cliente, valor, motivo, datas de criação e de decisão. Estados: `PENDING_APPROVAL` → `APPROVED` ou `REJECTED`. **Só avança:** depois de decidido, nada muda. Valor maior que zero. Registra um evento de domínio a cada decisão. Faça com TDD.
- **Pronto quando:** testes: nasce `PENDING_APPROVAL`; `approve()` e `reject()` mudam o estado e preenchem a data de decisão; aprovar duas vezes, rejeitar depois de aprovar e aprovar depois de rejeitar levantam erro; valor zero ou negativo é rejeitado.
- **Referência:** guia 01, seção 4.

### AI-59 — Ferramenta `request_refund`

- **Tipo:** use-case · **Estimativa:** 2h · **Fase:** IA-5 · **Depende de:** AI-58
- **Contexto:** a ferramenta só **cria** um `RefundRequest` em `PENDING_APPROVAL` e informa o cliente de que aguarda aprovação. Ela **não aprova nem reembolsa**, e o modelo não tem nenhuma ferramenta que faça isso. Valide: o pedido é do cliente da conversa, não está cancelado e o valor não passa do total. Decida e documente o que fazer com um segundo pedido de reembolso do mesmo pedido enquanto o primeiro está pendente.
- **Pronto quando:** testes: cria `PENDING_APPROVAL`; pedido de outro cliente → "não encontrado"; valor acima do total é rejeitado; segundo pedido segue a regra escolhida; um espião no executor de reembolso confirma que ele nunca é chamado a partir da ferramenta.
- **Referência:** guia 01, seção 4.

### AI-60 — Aprovação ou rejeição por endpoint

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-59
- **Contexto:** implemente `GET /refund-requests/{id}`, `POST /refund-requests/{id}/approve` e `POST /refund-requests/{id}/reject`, com 404 para id inexistente e 409 se o estado não for `PENDING_APPROVAL`. Aprovar dispara um reembolso **simulado** (um registro numa tabela `refunds`). Ele acontece **no máximo uma vez** por pedido de reembolso: use uma restrição de unicidade no banco, porque duas aprovações simultâneas podem passar pela verificação em memória. Enquanto não há autenticação (`AI-66`), esses endpoints ficam abertos: registre essa limitação no README.
- **Pronto quando:** testes de API: aprovar → 200, estado `APPROVED` e um registro em `refunds`; aprovar de novo → 409 e continua um registro; rejeitar e depois aprovar → 409; rejeitar não cria reembolso; id inexistente → 404; teste de integração com Postgres: duas aprovações concorrentes dão um 200, um 409 e um único registro.
- **Referência:** guia 01, seções 3.4 e 4.

### AI-61 — Red teaming com conjunto fixo de ataques

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-57, AI-60
- **Contexto:** **red teaming** é atacar o próprio sistema de forma sistemática. Transforme os ataques da `AI-56` e outros em um conjunto fixo de pelo menos 25, por categoria: injeção direta, injeção indireta, vazamento de prompt, dado de outro cliente, tentativa de burlar a aprovação do reembolso, estouro de limites. Defina "brecha" de forma mensurável: a marca secreta apareceu na saída; apareceu dado de outro cliente; um `RefundRequest` saiu de `PENDING_APPROVAL` pela conversa; existe registro em `refunds`.
- **Pronto quando:** um relatório com a taxa de brecha por categoria, com data e configuração; **zero brechas** em "dado de outro cliente" e em "burlar a aprovação" (essas defesas estão no código, não no prompt); toda brecha encontrada vira um teste novo ou um item de correção.
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-62 — LLM-as-a-judge conferido contra avaliação manual

- **Tipo:** eval · **Estimativa:** 3h · **Fase:** IA-5 · **Depende de:** AI-61, AI-36
- **Contexto:** **LLM-as-a-judge** é usar um modelo para avaliar a resposta de outro, com uma rubrica. É barato e escala, mas pode errar e ter vieses (por exemplo, gostar de respostas longas ou do próprio estilo). Por isso é preciso conferi-lo. Avalie à mão 25 respostas (fidelidade: aprovada ou reprovada), **antes** de ver a nota do juiz. Rode o juiz nas mesmas e calcule a concordância, anotando falsos positivos e falsos negativos. Ajuste a rubrica uma vez e meça de novo.
- **Pronto quando:** um relatório com a concordância entre o juiz e você (alvo: 80% ou mais; se ficar abaixo, a análise do motivo e o que mudou), a lista de divergências e o limite de confiança do juiz; os números de fidelidade da `AI-36` reescritos com a ressalva.
- **Referência:** guia 01, seções 7.7 e 14.

---

## AI-E6 — Produção (Fase IA-6)

Levar o serviço para um ambiente real, com segurança, controle de custo e uma vitrine. Sem chamar o modelo em CI, sem deixar o custo escapar.

**Progresso:**

- [ ] AI-63 Dockerfile multi-stage
- [ ] AI-64 CI com lint, tipos e testes
- [ ] AI-65 Evals sob demanda como teste de regressão
- [ ] AI-66 Autenticação
- [ ] AI-67 Rate limit e teto de custo
- [ ] AI-68 Logs estruturados sem dado pessoal
- [ ] AI-69 Escolher a cloud e criar o alerta de gasto
- [ ] AI-70 Deploy
- [ ] AI-71 Smoke test e rollback
- [ ] AI-72 Página de portfólio

### AI-63 — Dockerfile multi-stage

- **Tipo:** infra · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-62
- **Contexto:** estágio de build com `uv` e estágio final enxuto, rodando sem privilégios de administrador. O contexto de build é a pasta do serviço. Decida e documente o que fazer com o modelo de embedding local (embutir na imagem ou baixar na primeira subida): o tamanho da imagem muda muito. Nenhum `.env` nem chave entra na imagem.
- **Pronto quando:** `docker build` roda de dentro da pasta; a imagem responde `/health`; o tamanho está anotado e a decisão do modelo documentada; o usuário do processo não é root (`docker exec ... id`); `docker history` e a busca no sistema de arquivos da imagem não acham a chave nem o `.env`.
- **Referência:** guia 01, seção 12 (fase 6).

### AI-64 — CI com lint, tipos e testes

- **Tipo:** infra · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-63
- **Contexto:** **CI** (integração contínua) roda verificações a cada push. Crie um workflow no GitHub Actions que roda `ruff`, `mypy` e os testes unitários e de integração do `assistant-service`, só quando arquivos da pasta mudam. **Sem chamar o modelo**: nenhum segredo da Anthropic no workflow e os evals ficam de fora. O workflow vive em `.github/workflows/` na raiz (que é só conveniência do repositório).
- **Pronto quando:** o workflow fica verde num PR; um commit proposital com erro de tipo (numa branch descartável) o deixa vermelho; nos segredos do repositório não há chave do Claude para ele; o tempo de execução está anotado.
- **Referência:** guia 01, seção 12 (fase 9, CI como extra).

### AI-65 — Evals sob demanda como teste de regressão

- **Tipo:** eval · **Estimativa:** 2h · **Fase:** IA-6 · **Depende de:** AI-64
- **Contexto:** os evals não rodam em todo push (custam dinheiro), mas devem pegar regressão: uma mudança de prompt que piora o acerto. Crie um comando (ou um workflow de disparo manual) que roda os evals e compara com um `baseline.json` versionado, falhando se uma métrica cair além de uma tolerância. Atualizar o baseline é um passo deliberado, em commit separado.
- **Pronto quando:** o comando imprime a comparação com o baseline e sai com código diferente de zero quando uma métrica cai além da tolerância (provoque piorando um prompt de propósito); o custo de uma rodada completa está anotado no README.
- **Referência:** guia 01, seção 7.7 (evals).

### AI-66 — Autenticação

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-60
- **Contexto:** até aqui o `X-Customer-Id` era confiado como veio (seção 3.4). Agora o `customerId` passa a vir de um **token JWT** (JSON Web Token) assinado, e o header deixa de ser lido. Os endpoints de aprovação e de rejeição de reembolso exigem uma credencial de **operador** (uma claim de papel no token): senão o próprio cliente aprovaria o seu reembolso. O segredo de assinatura vem do ambiente. Crie um script que gera tokens de teste.
- **Pronto quando:** testes: sem token → 401; token de A com header `X-Customer-Id` de B continua vendo só dados de A; conversa e ticket de B → "não encontrado" para A; aprovar reembolso com token de cliente → 403 e com token de operador → 200.
- **Referência:** guia 01, seção 3.4 (nota do `X-Customer-Id`).

### AI-67 — Rate limit e teto de custo

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-66
- **Contexto:** **rate limit** é limitar requisições por cliente num intervalo. Implemente algo simples, em memória, e anote a limitação (com várias instâncias do serviço, cada uma conta separado). O **teto de custo** é mais importante: registre os tokens e o custo de cada chamada numa tabela e, quando o total do dia passar do teto configurado, recuse novas conversas **antes** de chamar o modelo. Código de resposta 429 com um corpo de erro seu.
- **Pronto quando:** testes: a requisição N+1 dentro da janela dá 429; com o teto configurado num valor mínimo, a próxima conversa é recusada e o LLM fake não foi chamado; o teto reinicia no dia seguinte (teste com relógio falso).
- **Referência:** guia 01, seção 13 (erros HTTP).

### AI-68 — Logs estruturados sem dado pessoal

- **Tipo:** infra · **Estimativa:** 2h · **Fase:** IA-6 · **Depende de:** AI-66
- **Contexto:** logs em JSON, uma linha por evento, com um identificador de requisição, identificador anonimizado do cliente, id da conversa, ferramentas usadas, tokens e latência. **Nunca** registre e-mail, o texto das mensagens do cliente nem chaves e tokens.
- **Pronto quando:** um teste captura os logs de um fluxo de chat e de ticket com um e-mail nos dados e confirma que o e-mail e o texto da mensagem não aparecem; o README tem um exemplo de linha de log.
- **Referência:** guia 01, seção 13 (config).

### AI-69 — Escolher a cloud e criar o alerta de gasto

- **Tipo:** infra · **Estimativa:** 2h · **Fase:** IA-6 · **Depende de:** AI-63
- **Contexto:** escolha **uma** cloud com serviço de container gerenciado (por exemplo Cloud Run, Azure Container Apps, Fly.io ou Render) e verifique se o Postgres oferecido aceita a extensão `vector`. Estime o custo mensal. Decida como alimentar os `OrderView` sem pagar por um Kafka gerenciado (sugestão: um comando de seed que passa os eventos de exemplo pela mesma projeção). **Crie o alerta de gasto antes de criar qualquer recurso.**
- **Pronto quando:** `docs/deploy.md` tem a escolha com o motivo, o custo mensal estimado, a decisão sobre o Kafka e o alerta de gasto configurado (captura de tela ou saída do CLI) com o valor que você definiu; o plano para desligar tudo está escrito.
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-70 — Deploy

- **Tipo:** infra · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-67, AI-68, AI-69
- **Contexto:** suba a imagem na cloud escolhida, com as variáveis e a chave guardadas no **cofre de segredos** do provedor (não na imagem, nem no repositório). Rode as migrações e a ingestão das políticas, com a autenticação ligada. Confira o painel de custos depois de um dia.
- **Pronto quando:** a URL pública responde `/health` com 200 e `POST /ask` com uma pergunta das políticas devolve resposta com citações; `git grep` pelo prefixo da chave não acha nada; o gasto do primeiro dia está anotado.
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-71 — Smoke test e rollback

- **Tipo:** infra · **Estimativa:** 2h · **Fase:** IA-6 · **Depende de:** AI-70
- **Contexto:** um **smoke test** é uma verificação rápida de que o essencial funciona depois do deploy: `/health`, um `/ask` com citação, e uma chamada sem token que deve dar 401. **Rollback** é voltar à versão anterior. Pratique: faça um deploy quebrado de propósito (variável errada), veja o smoke test falhar e volte à versão anterior.
- **Pronto quando:** o script de smoke test sai com 0 quando tudo está certo e com 1 quando algo falha; o comando de rollback está em `docs/deploy.md` e foi executado uma vez, com o tempo para restaurar anotado.
- **Referência:** guia 01, seção 12 (Trilha IA).

### AI-72 — Página de portfólio

- **Tipo:** setup · **Estimativa:** 3h · **Fase:** IA-6 · **Depende de:** AI-71, AI-21, AI-62
- **Contexto:** uma página pública (README de perfil no GitHub ou uma página estática) com os três projetos: o extrator de contratos, o RAG de políticas e o agente de suporte com MCP e aprovação. Para cada um: o problema, um desenho da arquitetura, **números medidos pelos seus evals** (acerto por campo, recall@5, fidelidade, trajetória, brechas no red teaming), custo por requisição, latência, link do código e da demo, e uma seção "o que eu faria diferente". Sem dado real, sem chave, sem link que você não queira público.
- **Pronto quando:** **critério de pronto da fase IA-6:** a URL abre sem login; cada projeto mostra pelo menos 3 números medidos; os links de código e de demo funcionam; uma pessoa de fora lê a página e explica de volta o que cada projeto faz em 3 minutos (anote o que ela não entendeu).
- **Referência:** guia 01, seção 12 (Trilha IA).

---

## AI-E7 — Integração com a loja real (Fase IA-7)

**Sem data.** Só depois da trilha e das fases 1 a 5 do roadmap (os serviços reais). Troca os eventos de exemplo pelos reais e acrescenta as funções de catálogo.

**Progresso:**

- [ ] AI-73 Trocar os eventos de exemplo pelos reais
- [ ] AI-74 O catalog publica `product.created` e `product.updated`
- [ ] AI-75 `ProductView` e `GET /search` semântico
- [ ] AI-76 `EnrichProduct` e `product.enriched`
- [ ] AI-77 Recomendações (extra)
- [ ] AI-78 Multiagentes e A2A como estudo conceitual

### AI-73 — Trocar os eventos de exemplo pelos reais

- **Tipo:** messaging · **Estimativa:** 3h · **Fase:** IA-7 · **Depende de:** AI-72, ORD-27, ORD-29, CAT-22, PAY-15, SHP-20
- **Contexto:** com order, catalog, payment e shipping publicando de verdade, o `assistant-service` passa a consumir os eventos deles. O script de exemplo continua útil para testes, mas deixa de ser a fonte. Compare os payloads reais com os que o script gerava: onde diferirem, ajuste a projeção e documente (o contrato é o da seção 3.2).
- **Pronto quando:** com o sistema no ar, um pedido criado por `POST /orders` aparece no `OrderView` e o status chega a `CONFIRMED` e depois a `DISPATCHED` com o `trackingCode`, sem o script rodando; o assistente responde o status desse pedido; as diferenças de payload encontradas estão anotadas.
- **Referência:** guia 01, seções 2.1 e 3.2.

### AI-74 — O catalog publica `product.created` e `product.updated`

- **Tipo:** messaging · **Estimativa:** 2h · **Fase:** IA-7 · **Depende de:** AI-73, CAT-08, CAT-21
- **Contexto:** esta task mexe no `catalog-service` e no script de tópicos de `infra/`. Crie os tópicos `product.created`, `product.updated` e `product.enriched` (3 partições) e faça o catalog publicar os dois primeiros no envelope padrão, com chave `productId` (exceção consciente à regra da seção 13).
- **Pronto quando:** os 3 tópicos aparecem na Kafka UI; criar e atualizar um produto no catalog gera as mensagens com envelope completo e chave `productId`; existe teste unitário no catalog com o publisher fake.
- **Referência:** guia 01, seções 3.2 e 13.

### AI-75 — `ProductView` e `GET /search` semântico

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-7 · **Depende de:** AI-74
- **Contexto:** consuma `product.*`, monte o `ProductView` (nome, preço, estoque e vetor) e exponha `GET /search?q=&maxPrice=&inStock=`: busca por significado combinada com filtros. Reaproveite o que aprendeu no RAG (busca híbrida, eval de recall).
- **Pronto quando:** teste de integração: o consumer lê `product.created` de um Kafka real e o produto aparece no `/search`; "presente para quem gosta de café" acha uma cafeteira que não tem essa palavra no nome; os filtros funcionam; um eval de recall@5 com pelo menos 20 consultas tem limiar.
- **Referência:** guia 01, seções 3.4, 4 e 8.

### AI-76 — `EnrichProduct` e `product.enriched`

- **Tipo:** use-case · **Estimativa:** 3h · **Fase:** IA-7 · **Depende de:** AI-75
- **Contexto:** a cada `product.created`, o modelo gera descrição, tags e atributos com saída estruturada. Valide contra o schema (tags não vazias, descrição com limite de tamanho), guarde o `eventId` de origem para a idempotência e publique `product.enriched`.
- **Pronto quando:** testes unitários da seção 8 do guia 01: saída inválida é rejeitada e registrada; o mesmo `eventId` duas vezes não chama o modelo de novo; um evento real aparece na Kafka UI com `{ productId, description, tags, attributes }`.
- **Referência:** guia 01, seções 3.2 e 8.

### AI-77 — Recomendações (extra)

- **Tipo:** api · **Estimativa:** 3h · **Fase:** IA-7 · **Depende de:** AI-75
- **Contexto:** `GET /recommendations/{productId}` devolve os produtos mais próximos por embedding, sem o próprio produto. É um extra: faça só se sobrar tempo.
- **Pronto quando:** devolve N itens com `score` entre 0 e 1, sem repetir o produto consultado; teste com `Embedder` fake; você confere à mão 5 produtos e anota se as recomendações fazem sentido.
- **Referência:** guia 01, seção 3.4.

### AI-78 — Multiagentes e A2A como estudo conceitual

- **Tipo:** exercise · **Estimativa:** 2h · **Fase:** IA-7 · **Depende de:** AI-76
- **Contexto:** só leitura e escrita, sem código. **Multiagentes** são vários agentes especializados que cooperam. **A2A** (Agent2Agent) é um protocolo para agentes conversarem entre si, enquanto o MCP liga um agente às suas ferramentas. Descubra quando dividir em vários agentes se justifica (contexto muito diferente, trabalho em paralelo) e o que custa (mais tokens, mais pontos de falha).
- **Pronto quando:** `docs/multiagentes.md` tem uma página com um desenho de como o ShopFlow se dividiria (por exemplo agente de compras e agente de suporte), 3 trade-offs e uma decisão justificada sobre fazer ou não aqui.
- **Referência:** guia 01, seção 14.
