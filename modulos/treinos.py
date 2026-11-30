"""CRUD de Treinos: ficha de exercícios de um aluno para um dia da semana."""

from . import dados, utils


def _nivel_idx(nivel):
    return dados.NIVEIS.index(nivel)


def escolher_aluno():
    """Lista os alunos e pede o ID. Retorna o aluno ou None."""
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return None
    for a in dados.alunos:
        status = "Ativo" if a["ativo"] else "Inativo"
        print(f"  {a['id']} - {a['nome']} ({a['modalidade']}, {a['nivel']}, {status})")
    aluno = dados.buscar_por_id(dados.alunos, utils.ler_inteiro("ID do aluno", 1, 999999))
    if aluno is None:
        print("Aluno não encontrado.")
    return aluno


def escolher_treino(aluno=None):
    """Pede o ID de um treino (opcionalmente restrito a um aluno)."""
    lista = [t for t in dados.treinos if aluno is None or t["aluno_id"] == aluno["id"]]
    if not lista:
        print("Nenhum treino encontrado.")
        return None
    for t in lista:
        a = dados.buscar_por_id(dados.alunos, t["aluno_id"])
        print(f"  {t['id']} - {a['nome']} - {t['dia']} ({len(t['itens'])} exercício(s))")
    treino = dados.buscar_por_id(lista, utils.ler_inteiro("ID do treino", 1, 999999))
    if treino is None:
        print("Treino não encontrado.")
    return treino


def exibir_treino(treino):
    aluno = dados.buscar_por_id(dados.alunos, treino["aluno_id"])
    print(f"\nTreino [{treino['id']}] - {aluno['nome']} - {treino['dia']} "
          f"({aluno['modalidade']}, {aluno['nivel']})")
    print("-" * utils.LARGURA)
    volume = 0.0
    for n, item in enumerate(treino["itens"], start=1):
        ex = dados.buscar_por_id(dados.exercicios, item["exercicio_id"])
        print(f"{n}. {ex['nome']} ({ex['grupo']})")
        print(f"   {item['series']}x{item['repeticoes']} | carga: {item['carga']:.1f} kg")
        volume += item["series"] * item["repeticoes"] * item["carga"]
    print("-" * utils.LARGURA)
    print(f"Volume total de carga: {volume:.1f} kg")


def _compativeis(aluno, treino):
    """Exercícios da modalidade do aluno, até o nível dele e ainda fora do treino."""
    usados = {i["exercicio_id"] for i in treino["itens"]}
    return [e for e in dados.exercicios
            if e["modalidade"] == aluno["modalidade"]
            and _nivel_idx(e["nivel"]) <= _nivel_idx(aluno["nivel"])
            and e["id"] not in usados]


def _adicionar_item(treino, aluno):
    if len(treino["itens"]) >= dados.MAX_EXERCICIOS_POR_TREINO:
        print(f"Limite de {dados.MAX_EXERCICIOS_POR_TREINO} exercícios por treino atingido.")
        return False
    opcoes = _compativeis(aluno, treino)
    if not opcoes:
        print("Não há exercícios compatíveis disponíveis para este aluno.")
        return False
    print("\nExercícios disponíveis (modalidade e nível do aluno):")
    for e in opcoes:
        print(f"  {e['id']} - {e['nome']} ({e['grupo']}, {e['nivel']})")
    id_ = utils.ler_inteiro("ID do exercício", 1, 999999)
    ex = next((e for e in opcoes if e["id"] == id_), None)
    if ex is None:
        print("Exercício inválido, já incluído ou incompatível com o aluno.")
        return False
    series = utils.ler_inteiro("Séries (1 a 10)", 1, 10)
    reps = utils.ler_inteiro("Repetições (1 a 50)", 1, 50)
    carga = utils.ler_decimal("Carga em kg (0 a 500)", 0, 500)
    treino["itens"].append({"exercicio_id": ex["id"], "series": series,
                            "repeticoes": reps, "carga": carga})
    print(f"'{ex['nome']}' adicionado ao treino.")
    return True


def criar_treino():
    utils.cabecalho("CRIAR TREINO")
    aluno = escolher_aluno()
    if aluno is None:
        return
    if not aluno["ativo"]:
        print("Aluno inativo não pode receber treino.")
        return
    dia = utils.ler_opcao("Dia da semana:", dados.DIAS)
    if any(t["aluno_id"] == aluno["id"] and t["dia"] == dia for t in dados.treinos):
        print(f"{aluno['nome']} já possui treino na {dia}. Altere o treino existente.")
        return
    treino = {"id": dados.proximo_id(dados.treinos), "aluno_id": aluno["id"],
              "dia": dia, "itens": []}
    while True:
        if _adicionar_item(treino, aluno) is False and not treino["itens"]:
            break
        if len(treino["itens"]) >= dados.MAX_EXERCICIOS_POR_TREINO or \
                not utils.confirmar("Adicionar outro exercício?"):
            break
    if treino["itens"]:
        dados.treinos.append(treino)
        print("\nTreino criado com sucesso!")
        exibir_treino(treino)
    else:
        print("\nTreino não criado: é preciso ao menos um exercício.")


def listar_treinos():
    utils.cabecalho("LISTA DE TREINOS")
    if not dados.treinos:
        print("Nenhum treino cadastrado.")
        return
    for t in dados.treinos:
        exibir_treino(t)


def consultar_treinos_aluno():
    utils.cabecalho("TREINOS DE UM ALUNO")
    aluno = escolher_aluno()
    if aluno is None:
        return
    treinos = [t for t in dados.treinos if t["aluno_id"] == aluno["id"]]
    if not treinos:
        print(f"{aluno['nome']} ainda não possui treinos.")
        return
    for t in sorted(treinos, key=lambda t: dados.DIAS.index(t["dia"])):
        exibir_treino(t)


def _alterar_dia(treino):
    dia = utils.ler_opcao("Novo dia:", dados.DIAS, atual=treino["dia"])
    if any(t["aluno_id"] == treino["aluno_id"] and t["dia"] == dia and t is not treino
           for t in dados.treinos):
        print("O aluno já possui treino nesse dia.")
        return
    treino["dia"] = dia
    print("Dia alterado.")


def _remover_item(treino):
    if len(treino["itens"]) == 1:
        print("O treino precisa ter ao menos um exercício. Use 'Excluir treino' se quiser removê-lo.")
        return
    n = utils.ler_inteiro("Número do exercício a remover", 1, len(treino["itens"]))
    removido = treino["itens"].pop(n - 1)
    ex = dados.buscar_por_id(dados.exercicios, removido["exercicio_id"])
    print(f"'{ex['nome']}' removido do treino.")


def _alterar_item(treino):
    n = utils.ler_inteiro("Número do exercício a alterar", 1, len(treino["itens"]))
    item = treino["itens"][n - 1]
    item["series"] = utils.ler_inteiro("Séries (1 a 10)", 1, 10, atual=item["series"])
    item["repeticoes"] = utils.ler_inteiro("Repetições (1 a 50)", 1, 50, atual=item["repeticoes"])
    item["carga"] = utils.ler_decimal("Carga em kg (0 a 500)", 0, 500, atual=item["carga"])
    print("Exercício atualizado.")


def alterar_treino():
    utils.cabecalho("ALTERAR TREINO")
    treino = escolher_treino()
    if treino is None:
        return
    aluno = dados.buscar_por_id(dados.alunos, treino["aluno_id"])
    while True:
        exibir_treino(treino)
        print("\n1 - Alterar dia\n2 - Adicionar exercício\n3 - Remover exercício\n"
              "4 - Alterar séries/repetições/carga\n0 - Voltar")
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            return
        elif opcao == "1":
            _alterar_dia(treino)
        elif opcao == "2":
            _adicionar_item(treino, aluno)
        elif opcao == "3":
            _remover_item(treino)
        elif opcao == "4":
            _alterar_item(treino)
        else:
            print("Opção inválida.")


def excluir_treino():
    utils.cabecalho("EXCLUIR TREINO")
    treino = escolher_treino()
    if treino is None:
        return
    exibir_treino(treino)
    if utils.confirmar("Confirma a exclusão do treino?"):
        dados.treinos.remove(treino)
        print("Treino excluído.")
    else:
        print("Operação cancelada.")


def menu_treinos():
    acoes = {"1": criar_treino, "2": listar_treinos, "3": consultar_treinos_aluno,
             "4": alterar_treino, "5": excluir_treino}
    while True:
        utils.cabecalho("GERENCIAR TREINOS")
        print("1 - Criar treino\n2 - Listar treinos\n3 - Consultar treinos de um aluno\n"
              "4 - Alterar treino\n5 - Excluir treino\n0 - Voltar")
        print(utils.LINHA)
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            return
        if opcao in acoes:
            acoes[opcao]()
            utils.pausar()
        else:
            print("Opção inválida.")