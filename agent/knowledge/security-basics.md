# Fundamentos de segurança para análise de vulnerabilidades

Este material apoia análises defensivas e educacionais. Use-o junto da skill `vulnerability-analysis`; ele não substitui a confirmação do escopo, a leitura do código nem a validação em um laboratório autorizado.

## Conceitos

- **Ativo:** dado, serviço ou recurso que precisa de proteção.
- **Ameaça:** situação ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza que pode ser explorada em determinadas condições.
- **Risco:** combinação contextual de probabilidade e impacto. Explique os fatores usados; não apresente uma nota como se fosse uma medição objetiva quando não houver evidência suficiente.
- **Confidencialidade, integridade e disponibilidade (CID):** confidencialidade limita o acesso a quem tem autorização; integridade protege a correção dos dados; disponibilidade mantém serviços utilizáveis. Uma falha pode afetar uma ou mais dessas propriedades.

## SQL Injection

SQL Injection acontece quando dados controlados externamente passam a ser interpretados como parte da sintaxe de uma consulta SQL. Procure o fluxo desde a entrada até a consulta: concatenação ou interpolação de entrada em uma instrução SQL é uma evidência importante, mas avalie também alcançabilidade, controles existentes e impacto.

A correção preferida é separar a estrutura da consulta dos valores, usando parâmetros vinculados pela API do banco de dados. Escape manual e validação de entrada não substituem parametrização. Para escolhas estruturais que não aceitam parâmetros (por exemplo, uma coluna de ordenação), use um mapa fechado de opções definidos pelo próprio programa. A conta do banco deve ter apenas as permissões necessárias, como uma camada adicional de redução de impacto.

Consulte a [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) e a [OWASP Query Parameterization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html).

## Classificação e ATT&CK

- **CWE-89** descreve a fraqueza de neutralização incorreta de elementos especiais em um comando SQL. É uma classificação de fraqueza, não uma prova de que um sistema específico é explorável. Consulte [MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html).
- **MITRE ATT&CK T1190 — Exploit Public-Facing Application** descreve uma técnica de acesso inicial que pode ser relevante quando um adversário explora uma aplicação acessível pela Internet. Não use T1190 automaticamente para toda SQL Injection: contexto, exposição e objetivo precisam corresponder. Consulte [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/).

## Boas práticas de análise

1. Confirme proprietário, autorização, alvo e limites antes de sugerir testes. Não solicite senhas, tokens ou dados pessoais.
2. Prefira começar por revisão estática do código e evidências já fornecidas. Faça testes somente em laboratório próprio e com dados fictícios.
3. Descreva o caminho de entrada até a operação sensível, o que foi observado e o que ainda é hipótese.
4. Separe impacto de probabilidade. Considere quais dados ou operações a conta do aplicativo pode alcançar e se a aplicação está exposta.
5. Recomende uma alteração pequena e específica. Para SQL Injection, prefira consultas parametrizadas.
6. Verifique a correção com revisão do código e casos funcionais locais equivalentes, sem acessar sistemas de terceiros ou extrair dados.
7. Registre limitações, risco residual e referências. Não invente pontuação de severidade quando faltarem dados.

## Referências adicionais

- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
