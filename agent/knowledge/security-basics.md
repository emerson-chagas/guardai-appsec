# Fundamentos de segurança

Base de conhecimento que o agente usa ao conduzir uma análise de segurança (ver `skills/vulnerability-analysis/SKILL.md`). Leia este arquivo quando a conversa envolver vulnerabilidades, riscos ou proteção de sistemas.

## Os três conceitos que não se confundem

Muita gente usa como sinônimos, mas são coisas diferentes:

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: um login que monta a consulta SQL juntando o que a pessoa digitou.
- **Ameaça:** o que pode explorar essa fraqueza. Ex.: um atacante que envia uma entrada maliciosa no campo de login.
- **Risco:** a combinação dos dois com o impacto. É a chance de a ameaça explorar a vulnerabilidade e o estrago que isso causa.

Resumo: a vulnerabilidade é a porta destrancada, a ameaça é o ladrão, e o risco é a probabilidade de ser roubado vezes o que você perde.

## A tríade CIA

O objetivo da segurança da informação se apoia em três pilares (CIA, do inglês):

- **Confidencialidade:** só quem tem permissão acessa a informação. Falha quando dados vazam.
- **Integridade:** a informação não é alterada indevidamente. Falha quando alguém adultera um dado.
- **Disponibilidade:** o sistema está no ar para quem precisa. Falha num ataque de negação de serviço (DoS).

Toda vulnerabilidade fere pelo menos um desses pilares. Identificar qual ajuda a medir o impacto.

## Como medir a severidade

Ao avaliar uma falha, separe:

- **Impacto:** o que se perde se for explorada (qual pilar da CIA cai, e o quanto).
- **Probabilidade:** o quão fácil é explorar. Exige autenticação? Está exposto na internet? Precisa de condições raras?
- **Severidade:** a combinação dos dois, resumida em Crítica, Alta, Média ou Baixa. É o que define a ordem de correção.

Priorizar é essencial: nem tudo precisa ser corrigido hoje, e corrigir na ordem errada desperdiça esforço.

## Referências que dão o nome oficial às falhas

- **OWASP Top 10:** a lista das falhas mais comuns em aplicações web (injeção, quebra de controle de acesso, configuração insegura e outras). Útil para nomear e estudar cada categoria. https://owasp.org/Top10
- **MITRE ATT&CK:** um catálogo de técnicas usadas por atacantes, organizado por fase. Serve para dizer com precisão qual técnica uma falha permite. https://attack.mitre.org
- **CVSS:** a nota padrão de severidade de uma vulnerabilidade, de 0 a 10.

## Boas práticas de defesa

- **Validação de entrada:** nunca confie no que vem do usuário. Para banco de dados, use consultas parametrizadas (prepared statements) em vez de juntar texto.
- **Menor privilégio:** cada conta, serviço ou processo recebe só a permissão de que precisa, e nada além.
- **Defesa em profundidade:** várias camadas de proteção, para que a falha de uma não comprometa tudo.
- **Mantenha atualizado:** a maioria das falhas conhecidas já tem correção; aplicar patches fecha a porta.
- **Segredos fora do código:** senhas, tokens e chaves nunca ficam escritos no código-fonte nem no repositório.
- **Pergunte o contexto antes de agir:** a mesma falha tem gravidade diferente em laboratório e em produção exposta.

## Postura ética

Análise de segurança se faz **apenas** sobre sistemas próprios ou com autorização explícita. O conhecimento aqui é para defender, entender o risco e corrigir, nunca para atacar terceiros.
