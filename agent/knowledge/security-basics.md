# Segurança básica para avaliar um caso

Uma **vulnerabilidade** é uma fraqueza, como inserir texto externo na estrutura de uma consulta SQL. Uma **ameaça** é um evento ou agente capaz de aproveitar essa fraqueza. O **risco** combina a chance de isso acontecer com o dano possível em um ambiente específico.

## O que pode ser afetado?

| Propriedade | Pergunta para o responsável | Exemplo de consequência |
| --- | --- | --- |
| Confidencialidade | Quem pode ler os dados? | Outra pessoa consulta um cadastro privado. |
| Integridade | Quem pode alterar os registros? | Uma alteração indevida muda o saldo do estoque. |
| Disponibilidade | Por quanto tempo o serviço pode parar? | Usuários legítimos ficam sem acesso. |

Analise cada propriedade separadamente. Uma consulta de leitura não comprova que seja possível apagar uma tabela.

## Matriz qualitativa do projeto

Escolha o maior impacto sustentado pelas evidências. Pontue a probabilidade considerando o caminho de acesso e os controles efetivos. Se faltarem dados essenciais, mantenha a dimensão pendente.

| Valor | Impacto | Probabilidade |
| --- | --- | --- |
| 1 | Efeito reversível em dados descartáveis | Exige acesso local restrito em ambiente isolado |
| 2 | Prejuízo limitado a um grupo ou a um serviço recuperável | Requer conta ou acesso a rede restrita |
| 3 | Exposição sensível, fraude relevante ou interrupção crítica | Entrada diretamente acessível sem autenticação e sem barreira eficaz conhecida |

Multiplique impacto por probabilidade. A severidade contextual é baixa para 1 ou 2, média para 3 ou 4, alta para 6 e crítica para 9. É uma convenção didática própria. Não corresponde ao CVSS. Um problema corrigido e retestado pode ser encerrado no escopo validado, sem forçar uma nota mínima.

## Como reduzir o risco

- Separe instruções SQL dos valores com parâmetros do driver. Para identificadores dinâmicos, use uma lista fechada de opções.
- Limite privilégios, restrinja interfaces administrativas e mantenha serviços atualizados.
- Guarde apenas verificadores de senha com sal, fora dos logs. Proteja o acesso administrativo com autenticação multifator.
- Antes de alterar infraestrutura, defina cópia de segurança, teste de restauração e caminho de retorno.

SQL Injection corresponde a [CWE-89](https://cwe.mitre.org/data/definitions/89.html). A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) descreve a exploração de uma aplicação pública para acesso inicial. Só use essa associação quando a exposição e o objetivo forem compatíveis. Um erro local de SQL, por si só, não demonstra uma invasão.
