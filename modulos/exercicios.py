"""CRUD de Exercícios (catálogo de exercícios da academia)."""
from . import dados, utils


def _usado_em_treino(exercicio_id):
    return any(i["exercicio_id"] == exercicio_id for t in dados.treinos for i in t["itens"])


def exibir_exercicio(e):
    print(f"[{e['id']}] {e['nome']} | {e['grupo']} | {e['modalidade']} | {e['nivel']}")


def _nome_unico(nome, modalidade, ignorar_id=None):
    return not any(e["nome"].lower() == nome.lower() and e["modalidade"] == modalidade
                   and e["id"] != ignorar_id for e in dados.exercicios)


def cadastrar_exercicio():
    utils.cabecalho("CADASTRAR EXERCÍCIO")
    nome = utils.ler_texto("Nome do exercício", minimo=3)
    grupo = utils.ler_opcao("Grupo muscular:", dados.GRUPOS)
    modalidade = utils.ler_opcao("Modalidade:", dados.MODALIDADES)
    nivel = utils.ler_opcao("Nível:", dados.NIVEIS)
    if not _nome_unico(nome, modalidade):
        print("\nJá existe um exercício com esse nome nessa modalidade.")
        return
    exercicio = {"id": dados.proximo_id(dados.exercicios), "nome": nome, "grupo": grupo,
                 "modalidade": modalidade, "nivel": nivel}
    dados.exercicios.append(exercicio)
    print(f"\nExercício cadastrado com sucesso! ID {exercicio['id']}.")


def listar_exercicios(lista=None, titulo="LISTA DE EXERCÍCIOS"):
    utils.cabecalho(titulo)
    lista = dados.exercicios if lista is None else lista
    if not lista:
        print("Nenhum exercício encontrado.")
        return
    for e in lista:
        exibir_exercicio(e)
    print(f"\nTotal: {len(lista)} exercício(s).")


def consultar_exercicio():
    utils.cabecalho("CONSULTAR EXERCÍCIOS")
    filtro = utils.ler_opcao("Filtrar por:", ["Modalidade", "Grupo muscular", "Nível", "Nome"])
    if filtro == "Modalidade":
        valor = utils.ler_opcao("Modalidade:", dados.MODALIDADES)
        resultado = [e for e in dados.exercicios if e["modalidade"] == valor]
    elif filtro == "Grupo muscular":
        valor = utils.ler_opcao("Grupo:", dados.GRUPOS)
        resultado = [e for e in dados.exercicios if e["grupo"] == valor]
    elif filtro == "Nível":
        valor = utils.ler_opcao("Nível:", dados.NIVEIS)
        resultado = [e for e in dados.exercicios if e["nivel"] == valor]
    else:
        valor = utils.ler_texto("Parte do nome").lower()
        resultado = [e for e in dados.exercicios if valor in e["nome"].lower()]
    listar_exercicios(resultado, "RESULTADO DA CONSULTA")


def alterar_exercicio():
    utils.cabecalho("ALTERAR EXERCÍCIO")
    if not dados.exercicios:
        print("Nenhum exercício cadastrado.")
        return
    ex = dados.buscar_por_id(dados.exercicios, utils.ler_inteiro("ID do exercício", 1, 999999))
    if ex is None:
        print("Exercício não encontrado.")
        return
    exibir_exercicio(ex)
    print("\nPressione Enter para manter o valor atual.")
    nome = utils.ler_texto("Nome", minimo=3, atual=ex["nome"])
    grupo = utils.ler_opcao("Grupo muscular:", dados.GRUPOS, atual=ex["grupo"])
    modalidade = utils.ler_opcao("Modalidade:", dados.MODALIDADES, atual=ex["modalidade"])
    nivel = utils.ler_opcao("Nível:", dados.NIVEIS, atual=ex["nivel"])

    # Regra: exercício já usado em treinos não pode mudar de modalidade/nível,
    # senão os treinos existentes ficariam incoerentes com os alunos.
    if _usado_em_treino(ex["id"]) and (modalidade != ex["modalidade"] or nivel != ex["nivel"]):
        print("\nAviso: o exercício está em treinos. Modalidade e nível não foram alterados.")
        modalidade, nivel = ex["modalidade"], ex["nivel"]

    if not _nome_unico(nome, modalidade, ignorar_id=ex["id"]):
        print("\nJá existe um exercício com esse nome nessa modalidade. Nada foi alterado.")
        return
    ex.update({"nome": nome, "grupo": grupo, "modalidade": modalidade, "nivel": nivel})
    print("\nExercício alterado com sucesso!")


def excluir_exercicio():
    utils.cabecalho("EXCLUIR EXERCÍCIO")
    if not dados.exercicios:
        print("Nenhum exercício cadastrado.")
        return
    ex = dados.buscar_por_id(dados.exercicios, utils.ler_inteiro("ID do exercício", 1, 999999))
    if ex is None:
        print("Exercício não encontrado.")
        return
    exibir_exercicio(ex)
    if _usado_em_treino(ex["id"]):
        print("\nNão é possível excluir: o exercício faz parte de treinos de alunos.")
        return
    if utils.confirmar("Confirma a exclusão?"):
        dados.exercicios.remove(ex)
        print("Exercício excluído.")
    else:
        print("Operação cancelada.")


def menu_exercicios():
    acoes = {"1": cadastrar_exercicio, "2": listar_exercicios, "3": consultar_exercicio,
             "4": alterar_exercicio, "5": excluir_exercicio}
    while True:
        utils.cabecalho("GERENCIAR EXERCÍCIOS")
        print("1 - Cadastrar exercício\n2 - Listar exercícios\n3 - Consultar exercícios\n"
              "4 - Alterar exercício\n5 - Excluir exercício\n0 - Voltar")
        print(utils.LINHA)
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            return
        if opcao in acoes:
            acoes[opcao]()
            utils.pausar()
        else:
            print("Opção inválida.")
