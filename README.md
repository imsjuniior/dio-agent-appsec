# DIO Agent · Mentor de segurança de aplicações

Especialização do [DIO Agent da Digital Innovation One](https://github.com/digitalinnovationone/dio-agent) para o desafio de cibersegurança da DIO. O mentor ajuda o estudante a justificar o risco de uma falha e a verificar se uma correção resolveu a causa. A especialização usa instruções em Markdown, sem treinar um modelo.

A mesma falha num exercício descartável e num serviço público pode ter consequências muito diferentes. Por isso o agente pede contexto antes de orientar mudanças. A melhoria escolhida combina **sete campos fixos e uma matriz de risco** para comparar avaliações.

## O que mudou

| Arquivo | Função |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Registra a nova habilidade na tabela e indica o conhecimento de segurança. |
| [Persona](agent/persona.md) | Orienta a fazer uma pergunta por vez e a separar fatos de hipóteses. |
| [Base de segurança](agent/knowledge/security-basics.md) | Define ameaça, vulnerabilidade, risco, tríade de segurança e critérios de pontuação. |
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Conduz a coleta de contexto, análise e reavaliação. |
| [Guia da habilidade](skills/vulnerability-analysis/README.md) | Propõe um teste de conversa sobre um servidor Ubuntu fictício. |
| [app.py](app.py) e [test_app.py](test_app.py) | Comparam as duas versões do login em SQLite e testam o uso de parâmetros. |

## Como conversar com o mentor

Instale o [Hermes Agent](https://hermes-agent.nousresearch.com/docs/) e configure um provedor de modelo de sua escolha. O custo depende do provedor. No terminal do VS Code, abra a raiz do projeto, onde fica o AGENTS.md. Se já baixou o ZIP, extraia e entre na pasta em vez de clonar.

```bash
git clone https://github.com/imsjuniior/dio-agent-appsec.git
cd dio-agent-appsec
hermes setup
hermes
```

O assistente de configuração só é necessário se o provedor ainda não estiver configurado. Não coloque chaves ou senhas no repositório.

**Primeira conversa** — “Tenho um servidor Ubuntu exposto na internet. Por onde começo?”

A primeira resposta deve pedir uma informação de contexto e aguardar. Se trouxer comandos ou uma nota de risco de imediato, a habilidade falhou nesse teste. Continue com o [cenário de aceitação](skills/vulnerability-analysis/README.md).

**Segunda conversa** — “Sou responsável pelo laboratório local em app.py. A base só contém dados fictícios em memória. Revise login_antes sem alterar arquivos. Explique a causa e me ajude a prever o que ocorre com D'Oeste.”

**Reavaliação** — “Agora revise apenas login e confira os testes em test_app.py. Qual evidência mostra que o valor foi separado da instrução? O que ainda não foi validado?”

## Experimento reproduzível

Com Python 3.12 e a biblioteca padrão, execute na raiz. O teste usa SQLite em memória e não abre servidor nem acessa contas reais.

```bash
python3 app.py
python3 -m unittest -v
```

| Campo | Registro da revisão local |
| --- | --- |
| Contexto e escopo | Banco descartável, duas pessoas fictícias e acesso local restrito. |
| Evidência e causa | Em login_antes, a concatenação faz o apóstrofo de D'Oeste alterar a estrutura da instrução. SQLite retorna OperationalError. A entrada pode interferir na lógica de seleção, característica de [CWE-89](https://cwe.mitre.org/data/definitions/89.html). |
| Impacto | 1. A consulta falha para um nome legítimo. Não houve exposição de dados reais nem modificação observada. |
| Probabilidade | 1. O acesso ao exercício é local e restrito. A falha de sintaxe em si é reproduzível. |
| Severidade | 1 × 1 = 1, baixa neste laboratório. Reavaliar se a aplicação for publicada. |
| Correção | Em login, o marcador de posição fica no SQL e o nome segue na tupla de parâmetros. O driver trata o apóstrofo como dado. A senha é verificada separadamente. |
| Validação e risco residual | Seis testes passaram. O login corrigido aceita os dois nomes válidos e rejeita senha incorreta e nome ausente. Um teste inspeciona os argumentos reais de execute. A variante antiga continua vulnerável por finalidade didática. |

O erro de sintaxe não demonstra um acesso indevido. [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) seria pertinente se uma aplicação pública fosse explorada para obter acesso inicial. Esse evento não ocorreu aqui. A correção segue a orientação da [OWASP sobre consultas parametrizadas](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html).

## Limites da validação

Os testes cobrem a consulta de login, sem avaliar uma aplicação de produção. O carregador de contexto do Hermes 0.19.0 leu o AGENTS.md e incluiu o caminho da nova habilidade. A sessão de chat parou na configuração do provedor de modelo. Os diálogos acima são testes propostos e a análise da tabela é uma revisão do código, sem atribuir respostas ao Hermes.
