# Evidências da demonstração

Esta pasta reúne capturas da conversa de apoio e da demonstração local do laboratório. As capturas da conversa são registros reais deste chat; não são saídas do Hermes nem do DIO Agent. As imagens `02-baseline-sqli.png` e `03-corrigido-sqli.png` registram a execução local realizada pelo estudante com dados fictícios.

## Capturas da conversa

- `conversa-01-escopo.png`: pergunta inicial para confirmar propriedade ou autorização antes de avaliar um servidor hipotético.
- `conversa-02-analise-app-vulnerable.png`: revisão estática do arquivo vulnerável e resumo de impacto e limites.
- `conversa-03-fluxo-sqli.png`: fluxo da entrada até a consulta, evidência da SQL Injection, classificação CWE-89 e análise de T1190 no contexto local.
- `conversa-04-comparacao-parametrizacao.png`: comparação entre a consulta vulnerável e os placeholders com parâmetros separados; diferenciação do armazenamento de senha em texto puro.
- `conversa-05-revisao-app-corrigido.png`: revisão estática do fluxo corrigido e limites do que essa revisão confirma.

## Demonstração local

- `02-baseline-sqli.png`: captura do laboratório vulnerável aceitando a entrada de teste.
- `03-corrigido-sqli.png`: captura da versão parametrizada recusando a mesma entrada.

As capturas foram mantidas sem recortes adicionais para preservar o contexto e não cortar frases. Antes da entrega, confira a legibilidade das imagens e confirme que não revelam credenciais, tokens ou dados pessoais.
