"""Armazenamento em memória (listas) e constantes do sistema NassauFit."""

MODALIDADES = ["Musculação", "Crossfit / Funcional", "FitDance"]
NIVEIS = ["Iniciante", "Intermediário", "Avançado"]
GRUPOS = ["Peito", "Costas", "Pernas", "Ombros", "Braços", "Abdômen", "Cardio", "Corpo inteiro"]
DIAS = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]
MAX_EXERCICIOS_POR_TREINO = 8

# Listas que guardam os dados enquanto o programa está aberto.
alunos = []      # {id, nome, cpf, idade, modalidade, nivel, ativo}
exercicios = []  # {id, nome, grupo, modalidade, nivel}
treinos = []     # {id, aluno_id, dia, itens: [{exercicio_id, series, repeticoes, carga}]}


def proximo_id(lista):
    """Gera o próximo ID sequencial da lista (nunca reutiliza IDs excluídos)."""
    return max((item["id"] for item in lista), default=0) + 1


def buscar_por_id(lista, id_):
    """Retorna o item com o ID informado, ou None se não existir."""
    for item in lista:
        if item["id"] == id_:
            return item
    return None


def carregar_exemplos():
    """Preenche as listas com dados de demonstração. Retorna False se já houver dados."""
    if alunos or exercicios or treinos:
        return False

    for nome, cpf, idade, mod, nivel, ativo in [
        ("Lucas Andrade", "11144477735", 28, "Musculação", "Intermediário", True),
        ("Camila Martins", "52998224725", 34, "FitDance", "Iniciante", True),
        ("Rafael Souza", "39053344705", 25, "Crossfit / Funcional", "Avançado", True),
        ("Beatriz Lima", "12345678909", 41, "Musculação", "Iniciante", False),
    ]:
        alunos.append({"id": proximo_id(alunos), "nome": nome, "cpf": cpf, "idade": idade,
                       "modalidade": mod, "nivel": nivel, "ativo": ativo})

    for nome, grupo, mod, nivel in [
        ("Supino reto", "Peito", "Musculação", "Iniciante"),
        ("Agachamento livre", "Pernas", "Musculação", "Intermediário"),
        ("Puxada frontal", "Costas", "Musculação", "Iniciante"),
        ("Desenvolvimento com halteres", "Ombros", "Musculação", "Intermediário"),
        ("Rosca direta", "Braços", "Musculação", "Iniciante"),
        ("Levantamento terra", "Costas", "Musculação", "Avançado"),
        ("Prancha abdominal", "Abdômen", "Musculação", "Iniciante"),
        ("Burpee", "Corpo inteiro", "Crossfit / Funcional", "Iniciante"),
        ("Kettlebell swing", "Corpo inteiro", "Crossfit / Funcional", "Intermediário"),
        ("Thruster", "Corpo inteiro", "Crossfit / Funcional", "Avançado"),
        ("Box jump", "Pernas", "Crossfit / Funcional", "Intermediário"),
        ("Aquecimento coreografado", "Cardio", "FitDance", "Iniciante"),
        ("Coreografia pop", "Cardio", "FitDance", "Intermediário"),
        ("Sequência de alta intensidade", "Cardio", "FitDance", "Avançado"),
    ]:
        exercicios.append({"id": proximo_id(exercicios), "nome": nome, "grupo": grupo,
                           "modalidade": mod, "nivel": nivel})

    treinos.append({"id": 1, "aluno_id": 1, "dia": "Segunda", "itens": [
        {"exercicio_id": 1, "series": 4, "repeticoes": 10, "carga": 60.0},
        {"exercicio_id": 3, "series": 3, "repeticoes": 12, "carga": 45.0},
        {"exercicio_id": 2, "series": 4, "repeticoes": 8, "carga": 80.0},
    ]})
    treinos.append({"id": 2, "aluno_id": 2, "dia": "Quarta", "itens": [
        {"exercicio_id": 12, "series": 1, "repeticoes": 10, "carga": 0.0},
        {"exercicio_id": 13, "series": 3, "repeticoes": 15, "carga": 0.0},
    ]})
    return True