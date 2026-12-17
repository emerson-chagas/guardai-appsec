# 🛡️ GuardAI — DIO Agent especializado em AppSec

> Projeto do desafio **"GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades"** — Bootcamp Santander Cibersegurança do Zero à Prática ([DIO](https://dio.me)).

Este repositório parte do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e o **especializa em segurança de aplicações (AppSec)**. A ideia do desafio: não treinar um modelo, e sim ensinar o agente **só com arquivos**, para que ele conduza uma análise de vulnerabilidade como um profissional faria — perguntando o contexto antes de sugerir qualquer coisa.

---

## A especialização, e por quê

Em vez de responder direto "isso tem uma falha", o GuardAI primeiro entende o contexto (produção ou laboratório, exposto ou não, se lida com dados de pessoas), depois avalia **impacto, probabilidade e severidade**, cita **OWASP / MITRE ATT&CK** e só então orienta a correção, levando a pessoa a reescrever o próprio código. Escolhi essa abordagem porque um scanner aponta falhas, mas não ensina a pensar como quem defende.

## Arquivos criados ou alterados

| Arquivo | O que é |
|---------|---------|
| `skills/vulnerability-analysis/SKILL.md` | **Criado.** O roteiro que o agente segue (contexto → identificação → risco → correção → validação). |
| `skills/vulnerability-analysis/README.md` | **Criado.** Explica a skill para pessoas. |
| `agent/knowledge/security-basics.md` | **Criado.** Fundamentos: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas. |
| `agent/persona.md` | **Alterado.** Trecho definindo a postura do agente em segurança. |
| `AGENTS.md` | **Alterado.** Nova linha na tabela de skills e referência ao conhecimento. |
| `examples/app.py` | **Criado.** Login vulnerável a SQL Injection (laboratório), para testar o agente. |
| `examples/app_seguro.py` | **Criado.** A mesma função corrigida com consulta parametrizada. |

## Como rodar o agente no harness

1. Instale um harness (ex.: **Hermes**) pela documentação oficial dele.
2. Baixe este repositório (`git clone` ou Download ZIP) e abra o harness **no terminal aberto na pasta do projeto**. Aberto em outro lugar, ele não encontra os arquivos.
3. O harness lê o `AGENTS.md` sozinho. Peça algo como: *"Sou especialista em AppSec, analise o `examples/app.py`, explique a exploração, cite a técnica do MITRE ATT&CK e me ajude a corrigir."*
4. Troque para a versão parametrizada (`examples/app_seguro.py`) e peça uma nova varredura, para confirmar que o SQL Injection foi mitigado.

## A melhoria que escolhi

Padronizei a saída da análise sempre no mesmo formato — **impacto, probabilidade e severidade** — para dar pra comparar casos diferentes, e incluí o par `app.py` / `app_seguro.py` como evidência do antes e depois.

> 📸 Dica para a entrega: coloque na pasta `docs/` os prints da análise do `app.py`, das perguntas de contexto que o agente faz e, se quiser, da mesma pergunta num chat genérico para comparar.

---

## Sobre o DIO Agent (projeto base)

O DIO Agent é um agente de IA que acompanha estudantes da DIO. Ele roda em qualquer harness compatível com o padrão `AGENTS.md` e já traz skills de estudo (plano de estudos, destravar desafio, explicar conceito, pesquisa na web, revisão de portfólio e caminho AI Builder). A estrutura completa e as instruções do agente estão em [`AGENTS.md`](AGENTS.md). Projeto original: https://github.com/digitalinnovationone/dio-agent

*Autor da especialização: Emerson Chagas — [github.com/emerson-chagas](https://github.com/emerson-chagas)*
