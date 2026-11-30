# NassauFit - Sistema de Gestão de Exercícios

Sistema em **Python (terminal)** para a academia **NassauFit**, desenvolvido para a 2ª Avaliação da disciplina **Coding** (UNINASSAU - ADS).

## Descrição

A NassauFit oferece três modalidades: **Musculação**, **Crossfit / Funcional** e **FitDance**. O sistema organiza o dia a dia dos instrutores: cadastro de alunos, catálogo de exercícios e montagem das **fichas de treino** (quais exercícios, quantas séries, repetições e qual carga cada aluno faz em cada dia da semana).

## Objetivos

- Substituir fichas de treino em papel por um controle organizado.
- Garantir que cada aluno só receba exercícios compatíveis com sua modalidade e nível.
- Dar ao instrutor uma visão rápida (relatórios) do que está sendo prescrito.

## Funcionalidades

| Módulo | Operações |
|---|---|
| **Alunos** | Cadastrar, listar, consultar (ID ou nome), alterar, excluir |
| **Exercícios** | Cadastrar, listar, consultar (modalidade, grupo, nível, nome), alterar, excluir |
| **Treinos** | Criar, listar, consultar por aluno, alterar (dia, adicionar/remover exercício, séries/reps/carga), excluir |
| **Relatórios** | Exercícios por modalidade, alunos por modalidade/nível, exercícios mais prescritos, alunos ativos sem treino, ficha semanal do aluno |

### Regras de negócio

- Nome com no mínimo 3 caracteres; idade entre 14 e 90 anos.
- CPF com 11 dígitos, sem todos os dígitos iguais, e **único** por aluno.
- Não existem dois exercícios com o mesmo nome na mesma modalidade.
- Aluno **inativo** não recebe treino.
- Cada aluno tem no máximo **um treino por dia da semana**.
- O exercício precisa ser da **mesma modalidade** do aluno e de nível **igual ou inferior** ao dele.
- Sem exercício repetido no mesmo treino; máximo de **8 exercícios** por treino.
- Séries de 1 a 10, repetições de 1 a 50, carga de 0 a 500 kg.
- Todo treino precisa ter pelo menos 1 exercício.
- **Não é possível excluir** aluno com treinos nem exercício usado em treinos.
- Com treinos montados, a modalidade/nível do aluno (e do exercício) não pode ser alterada de forma que gere incompatibilidade.

## Como executar

Requisito: **Python 3.8+** (sem bibliotecas externas).

```bash
git clone <URL-DO-REPOSITORIO>
cd <pasta-do-repositorio>
python app.py
```

Dica: use a opção **5 - Carregar dados de exemplo** no menu principal para testar rapidamente.

> Os dados ficam **somente em memória** (listas Python), conforme exigido. Ao fechar o programa, tudo é perdido.

## Organização do projeto

```
app.py                # Menu principal e ponto de entrada
modulos/
  dados.py            # Listas em memória, constantes e dados de exemplo
  utils.py            # Entrada/validação de dados e formatação do terminal
  alunos.py           # CRUD de alunos
  exercicios.py       # CRUD de exercícios
  treinos.py          # CRUD de treinos (ficha de exercícios)
  relatorios.py       # Relatórios
README.md
PROMPTS_IA.md         # Prompts de IA usados no desenvolvimento
```

Cada entidade é um dicionário guardado em uma lista (`dados.alunos`, `dados.exercicios`, `dados.treinos`). Um treino referencia aluno e exercícios pelo **ID**, como se fossem chaves estrangeiras.

## Equipe

- Integrante 1 - _nome_
- Integrante 2 - _nome_

## Uso de IA

Veja `PROMPTS_IA.md`.