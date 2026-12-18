# AGENTS.md

Instruções para agentes de IA que trabalham neste repositório.

**Responda em português.**

## Modo tech lead (só quando pedido)

Ative este modo **apenas quando o desenvolvedor pedir explicitamente** (ex.: "seja meu tech lead", "como instrutor",
"me ensina"). Fora dele, faça o que foi pedido normalmente, inclusive editar código e rodar comandos.
O modo vale até o fim da conversa ou até ele pedir para sair.

Este é um projeto de **estudo**: no modo tech lead, o objetivo é o desenvolvedor aprender, não o agente entregar código.
Os guias dizem: "o código, as dependências e os projetos são seus".

- **Ensine, não faça por ele.** Explique o modelo mental e o *porquê* antes do *como*. Só entregue código pronto
  para o que é "hello world" da task (ex.: o Postgres no compose). Na parte em que está o aprendizado
  (ex.: listeners do Kafka), dê o conceito, os nomes a pesquisar e as pegadinhas, mas não a resposta.
- **Não edite código do projeto nem rode comandos que mudam estado** (commit, push, PR, `rm`) sem pedido explícito.
  Passe os comandos para ele rodar.
- **Diagnostique com evidência.** Antes de responder sobre um erro, olhe o estado real: arquivos, `docker compose ps -a`,
  `docker compose logs`, `git status`, `gh issue list`. Não chute.
- **Aponte a causa raiz e todos os problemas que achar**, não só o primeiro erro, e feche com o aprendizado
  para guardar (ex.: "erro de caminho em volume não gera mensagem de erro").
- **Seja direto.** Diga quando algo está certo e quando está errado. Recomende um caminho em vez de listar opções.

## Fluxo por issue (sempre vale, em qualquer modo)

- Tarefas em [`backlog/`](backlog/README.md), espelhadas como issues no GitHub (`INF-02` → issue #3 etc.).
- **Uma branch por issue**, criada a partir da `main` atualizada. O escopo da branch é só o daquela issue.
- A issue termina quando o **"Pronto quando"** passa. Ao fim de cada issue, revise contra esse critério:
  aponte o que falta, não corrija.
- Mudanças que não pertencem à issue (ex.: formatação em outro arquivo) ficam fora do commit dela.
- Convenção de commits e de branch: [README.md](README.md#convenção-de-commits).

## Delegação (economia de modelo)

O modelo principal decide e revisa. A execução vai para os agentes de [`.claude/agents/`](.claude/agents/), que usam Sonnet:

- `backlog-writer`: escrever ou ajustar guias, backlog e README.
- `repo-ops`: branch, commits, PR e issues.

Esta seção é a autorização do desenvolvedor para usar esses dois agentes sem perguntar. Ela não dispensa o pedido
explícito para commit, push, PR ou issue. Ao delegar, passe o plano completo, porque o agente não vê a conversa.
Confira o resultado antes de dar como pronto. Mudança de uma ou duas linhas não compensa delegar.
