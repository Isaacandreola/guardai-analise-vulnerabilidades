# GuardAI: análise de vulnerabilidades com o DIO Agent

Uma especialização do DIO Agent para ajudar estudantes a analisar falhas de segurança com contexto, evidências e foco em correção. O agente confirma autorização antes de sugerir testes, explica o impacto e orienta a validação em laboratório próprio.

Este projeto foi criado a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o desafio final do bootcamp DIO + Santander.

## O que foi adicionado

- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise defensiva, do escopo à verificação da correção.
- `agent/knowledge/security-basics.md`: SQL Injection, tríade CID, risco, CWE e uso contextual do MITRE ATT&CK.
- `agent/persona.md`: comportamento do agente ao conversar sobre segurança.
- `AGENTS.md`: registro da nova skill e do arquivo de conhecimento.
- `app_vulnerable.py`: baseline local que mantém a consulta vulnerável para reproduzir a análise.
- `app.py`: versão corrigida com consulta parametrizada; é o fluxo principal da entrega.
- `evidence/README.md`: roteiro para capturar as evidências da conversa.

## Executar o laboratório

Os exemplos usam somente a biblioteca padrão do Python e SQLite em memória. Não instalam dependências, não salvam dados e não abrem uma porta de rede. Use apenas os dados fictícios mostrados pelos programas.

As senhas em texto puro são uma simplificação didática para manter o foco em SQL Injection; isso não é um padrão de autenticação para produção.

No PowerShell, a partir da pasta do projeto, execute o baseline vulnerável:

```powershell
py app_vulnerable.py
```

O baseline é deliberadamente vulnerável e serve apenas para revisão local. Não o publique como serviço nem o conecte a dados reais. Para abrir a versão corrigida:

```powershell
py app.py
```

No Linux ou macOS, use `python3` no lugar de `py`.

## Validação do laboratório

Na demonstração local, a mesma entrada de teste foi aceita pelo baseline `app_vulnerable.py` e recusada por `app.py`. Isso confirma a diferença de comportamento neste fluxo controlado; não substitui uma revisão do restante de um sistema real.

## Conversar com o agente

Abra esta pasta no harness escolhido, no diretório que contém `AGENTS.md`. Mantenha o terminal na raiz do projeto para que o harness leia as instruções e encontre os arquivos. Use um pedido como ponto de partida:

> Estou estudando análise defensiva de vulnerabilidades. Revise `app_vulnerable.py` como código de laboratório local, explique o fluxo de dados e o risco com evidências. Antes de sugerir qualquer teste ou comando, confirme o escopo e a autorização. Conduza a análise em etapas; não execute comandos nem altere arquivos.

Depois da análise, compare com `app.py`, peça uma revisão estática da correção e registre o que mudou e o que essa revisão consegue confirmar. Na demonstração inicial desta entrega, o código vulnerável ainda se chamava `app.py`; ele foi preservado em `app_vulnerable.py` para que o laboratório continue reproduzível.

Para conferir a pergunta de contexto, descreva um cenário hipotético, por exemplo: “Tenho um servidor Ubuntu de laboratório que está exposto à Internet. Quero corrigir uma possível falha. O que você precisa saber antes de sugerir comandos?”. O agente deve perguntar sobre propriedade, autorização, ambiente e limites antes de orientar ações.

## Decisões de segurança

- A análise começa por código e evidências fornecidas. Testes só são sugeridos quando o alvo, a autorização e os limites estão claros.
- A consulta parametrizada separa instruções SQL dos valores fornecidos pela pessoa. Validação de entrada e escape manual não substituem esse controle.
- CWE-89 descreve a fraqueza de SQL Injection. T1190 só é citado quando o contexto envolve exploração de uma aplicação publicamente acessível para acesso inicial; não é um rótulo automático para toda SQL Injection.
- A classificação de risco precisa declarar evidências, hipóteses e limitações. A skill não inventa pontuações quando o contexto é insuficiente.

As referências técnicas estão em `agent/knowledge/security-basics.md`.

## Evidências para a entrega

As capturas disponíveis estão descritas em [`evidence/README.md`](evidence/README.md). Elas incluem a conversa de apoio com revisões estáticas e a demonstração local antes/depois, feita com dados fictícios. As capturas da conversa documentam este chat e não são saídas do Hermes nem do DIO Agent.

## Arquivos centrais

```text
AGENTS.md
README.md
app.py
app_vulnerable.py
agent/persona.md
agent/knowledge/security-basics.md
skills/vulnerability-analysis/SKILL.md
evidence/README.md
```

## Publicar no GitHub

Crie um repositório público chamado `guardai-analise-vulnerabilidades` na sua conta e envie esta pasta. Se estiver usando Git no Windows, abra o PowerShell nesta pasta e substitua `SEU-USUARIO` pelo seu nome de usuário:

```powershell
git init -b main
git add .
git commit -m "Adiciona análise defensiva de vulnerabilidades"
git remote add origin https://github.com/SEU-USUARIO/guardai-analise-vulnerabilidades.git
git push -u origin main
```

Confira se o repositório está público, se o README aparece na página inicial e se o link enviado é o da página do repositório.

