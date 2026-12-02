# Uso de IA no desenvolvimento

Ferramenta utilizada: Claude (Anthropic). Todo o código foi lido, testado e é compreendido pelos integrantes.

## Prompt 1 - Definição do escopo

**Prompt:** "Quero fazer o projeto de Coding sobre uma academia, focado na gestão de exercícios físicos. Não quero um site, quero um programa de terminal em Python baseado no PDF da avaliação. Tenho o HTML/CSS do site da academia NassauFit como referência do tema."

**Objetivo:** transformar o tema do site (modalidades Musculação, Crossfit/Funcional e FitDance) em um sistema de terminal que cumpra os requisitos do PDF.

**Resultado:** proposta com 3 entidades (Alunos, Exercícios, Treinos), todas com CRUD, mais relatórios; dados em listas e código dividido em módulos.

## Prompt 2 - Regras de negócio

**Prompt:** "Quais regras de negócio fazem sentido para ligar alunos, exercícios e treinos numa academia?"

**Objetivo:** ter validações coerentes com o tema (critério de 2,0 pontos).

**Resultado:** regras de compatibilidade de modalidade e nível, um treino por dia, bloqueio de exclusão de itens em uso, limites de séries/repetições/carga.

## Prompt 3 - Organização do código

**Prompt:** "Organize o código em módulos com funções reutilizáveis de leitura e validação de dados (input) para evitar repetição."

**Objetivo:** boa organização e qualidade do código.

**Resultado:** `utils.py` com `ler_texto`, `ler_inteiro`, `ler_decimal`, `ler_opcao`, `ler_cpf` e `confirmar`, usadas por todos os módulos.