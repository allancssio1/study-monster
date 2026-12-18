# Backlog do ShopFlow — épicos e tasks

Este backlog transforma os guias [`01-arquitetura-e-roadmap.md`](../01-arquitetura-e-roadmap.md) e [`02-guia-linguagens.md`](../02-guia-linguagens.md) em trabalho executável. Cada **épico** agrupa um tema de um serviço; cada **task** é um passo de tamanho médio (algumas horas), com ponto de partida e critério de pronto. Nenhuma task traz código: o código é seu.

## Arquivos

| Arquivo | Prefixo | Conteúdo | Fases |
|---|---|---|---|
| [`00-infra-local.md`](./00-infra-local.md) | `INF` | Docker Compose: infra local e sistema completo | 0 e 6 |
| [`01-order-service.md`](./01-order-service.md) | `ORD` | NestJS / TypeScript, contexto Ordering | 1 a 4 e 6 |
| [`02-catalog-service.md`](./02-catalog-service.md) | `CAT` | FastAPI / Python, contexto Catalog & Inventory | 2, 3 e 6 |
| [`03-payment-service.md`](./03-payment-service.md) | `PAY` | Spring Boot / Java, contexto Payments | 3 e 6 |
| [`04-notification-service.md`](./04-notification-service.md) | `NOT` | Go, contexto Notification | 4 e 6 |
| [`05-shipping-service.md`](./05-shipping-service.md) | `SHP` | Laravel / PHP, contexto Shipping | 5 e 6 |
| [`06-kubernetes.md`](./06-kubernetes.md) | `K8S` | Plataforma, apps e exercícios no kind | 7 |
| [`07-terraform.md`](./07-terraform.md) | `TF` | Plataforma como código | 8 |
| [`08-assistant-service.md`](./08-assistant-service.md) | `AI` | **Trilha IA**: Python, LLM, RAG, agente, MCP e produção (FastAPI / Python + Claude, contexto Assistance) | IA-1 a IA-7 |

Os extras (fase 9 do roadmap) ficam fora: escolha um deles quando chegar lá e peça os épicos.

## Como ler uma task

- **Tipo:** `setup`, `domain`, `use-case`, `api`, `persistence`, `messaging`, `test-integration`, `test-e2e`, `infra`, `exercise` ou `eval`. O `eval` mede a qualidade da saída de um modelo de linguagem (LLM) sobre um conjunto fixo de casos e compara com um limiar. O resultado varia e a chamada custa token, por isso o eval roda sob demanda e não faz parte do teste padrão.
- **Estimativa:** horas inteiras (1 a 3) para a task. Só as tasks `AI-*` têm este campo, porque a Trilha IA tem prazo por semana (veja o arquivo 08). É estimativa, não promessa.
- **Fase:** a fase do roadmap (seção 12 do guia 01) em que a task deve ser feita. Na Trilha IA as fases são `IA-1` a `IA-7`.
- **Depende de:** IDs que precisam estar prontos antes. Dependência entre serviços aparece explícita (por exemplo, `CAT-22` depende de `ORD-27`).
- **Contexto:** o que fazer e por quê, sem receita.
- **Pronto quando:** critérios que você consegue verificar (teste que existe e passa, comportamento observável).
- **Referência:** onde ler no guia.

IDs: `<PREFIXO>-E<n>` é épico e `<PREFIXO>-<nn>` é task. A numeração das tasks é contínua dentro do serviço e **segue a ordem sugerida de execução**.

## Regras do jogo

1. **TDD nas camadas de domínio e de casos de uso:** o teste unitário faz parte da mesma task da implementação. Escreva o teste, veja falhar pelo motivo certo, faça passar, refatore.
2. **Integração e e2e são tasks próprias** (`test-integration`, `test-e2e`), porque exigem containers e demoram mais.
3. **Uma fase só fecha** quando as tasks de validação dela (`exercise`) passam. Não avance antes.
4. **Marque** `[x]` nos checklists de progresso de cada épico conforme termina.
5. Commits seguem a convenção da seção 13 do guia 01 (`feat(order): ...`, `test(catalog): ...`).
6. **Cada serviço é autocontido:** nenhum serviço importa código de outra pasta, e cada um tem o próprio `.gitignore`, `.dockerignore`, `.env.example` e `README.md`. Configuração só por variável de ambiente. Contratos entre serviços (envelope, tópicos, filas) existem só como documentação, nunca como código compartilhado; se dois serviços precisam do mesmo formato, cada um implementa o seu. A raiz do repositório (guias, `backlog/`, `infra/`, `k8s/`, `terraform/`) é só conveniência e poderia ser dividida em repositórios sem alterar nenhum serviço.

## Ordem de execução por fase

> **Caminho atual: `INF-07` → Trilha IA (`AI-01` em diante).** As fases 1 a 8 abaixo ficam **pausadas** e são retomadas depois da trilha. A primeira sugestão para retomar é o `catalog-service`, porque também é Python. A `INF-08` (RabbitMQ) é feita antes da task de escalonamento da IA-4 (`AI-49`). A Trilha IA não depende dos outros serviços: um script publica eventos de exemplo no Kafka no lugar deles (`AI-38`). Só a `AI-E7` espera pelos serviços reais.

| Fase | Foco | Tasks |
|---|---|---|
| 0 | Fundamentos e infra | `INF-01` a `INF-08` |
| IA-1 | Python na prática | `AI-01` a `AI-09` |
| IA-2 | Extrator de contratos | `AI-10` a `AI-21` |
| IA-3 | RAG com citações | `AI-22` a `AI-37` |
| IA-4 | Agente de suporte | `AI-38` a `AI-52` |
| IA-5 | MCP, guardrails e aprovação humana | `AI-53` a `AI-62` |
| IA-6 | Produção | `AI-63` a `AI-72` |
| IA-7 | Integração com a loja real (sem data, depois das fases 1 a 5) | `AI-73` a `AI-78` |
| 1 | order-service sozinho | `ORD-01` a `ORD-11`, `ORD-15` a `ORD-23` |
| 2 | catalog + primeiro Kafka | `CAT-01` a `CAT-10`, `CAT-12` a `CAT-22`, `CAT-25`, `ORD-25` a `ORD-27` |
| 3 | payment + saga completa | `PAY-01` a `PAY-18`, `ORD-12` a `ORD-14`, `ORD-24`, `ORD-28` a `ORD-30`, `CAT-11`, `CAT-23`, `CAT-24` |
| 4 | notification + RabbitMQ | `NOT-01` a `NOT-13`, `ORD-31` a `ORD-33` |
| 5 | shipping (Laravel) | `SHP-01` a `SHP-25` |
| 6 | containers | `ORD-34`, `CAT-26`, `PAY-19`, `NOT-14`, `SHP-26`, `INF-09` a `INF-12` |
| 7 | Kubernetes | `K8S-01` a `K8S-18` |
| 8 | Terraform | `TF-01` a `TF-13` |

Dentro de uma fase, alterne entre serviços só quando uma dependência pedir. O caminho crítico das primeiras fases é: `ORD-23` (order persistindo) → `ORD-27` (order publicando no Kafka) → `CAT-22` (catalog reservando) → `PAY-16` (payment cobrando) → `ORD-29` (order confirmando).

## Dependências entre serviços (visão rápida)

| Quem espera | Espera por | Motivo |
|---|---|---|
| `CAT-21`, `CAT-22` | `ORD-25`, `ORD-27` | O catalog consome `order.created` publicado pelo order |
| `PAY-16` | `CAT-21` | O payment consome `stock.reserved` publicado pelo catalog |
| `ORD-28`, `ORD-29` | `CAT-21`, `PAY-15` | O order consome eventos de estoque e pagamento |
| `CAT-23` | `ORD-27` | O catalog consome `order.cancelled` |
| `SHP-21` | `ORD-12` | O shipping precisa do `customerEmail` em `order.confirmed` |
| `NOT-13`, `SHP-25` | `ORD-33`, `NOT-04` | Comandos de e-mail precisam chegar e o template `order-shipped` precisa existir |
| `K8S-07` a `K8S-11` | `*-34`/`*-26`/`*-19`/`*-14` | Cada app precisa da imagem Docker |
| `TF-01` | `K8S-14` | Faça na mão antes de virar código |
| `AI-01` | `INF-07` | A Trilha IA começa quando a infra local e o exercício de Kafka estão prontos |
| `AI-49` | `INF-08` | O escalonamento usa exchange, fila e DLQ do RabbitMQ, que você pratica na `INF-08` |
| `AI-73` | `ORD-27`, `ORD-29`, `CAT-22`, `PAY-15`, `SHP-20` | O assistant troca os eventos de exemplo pelos publicados pelos serviços reais |
| `AI-74` | `CAT-08`, `CAT-21` | O catalog passa a publicar `product.created` e `product.updated` |

## Publicar como GitHub Issues

Os arquivos seguem um formato fixo (títulos `##` para épicos e `###` para tasks, campos em negrito) para um script poder converter cada seção em issue, com labels por serviço e tipo e uma milestone por fase. No arquivo 08, a milestone é a fase `IA-n` e o campo `Estimativa` pode virar label ou campo da issue.
