"""CRUD de Alunos."""

from modulos import dados, utils


def _tem_treinos(aluno_id):
    return any(t["aluno_id"] == aluno_id for t in dados.treinos)


def exibir_aluno(a):
    status = "Ativo" if a["ativo"] else "Inativo"
    print(f"[{a['id']}] {a['nome']} | CPF {utils.formatar_cpf(a['cpf'])} | {a['idade']} anos")
    print(f"     {a['modalidade']} - {a['nivel']} - {status}")


def _pedir_cpf_unico(ignorar_id=None, atual=None):
    while True:
        cpf = utils.ler_cpf("CPF (11 dígitos)", atual)
        repetido = any(a["cpf"] == cpf and a["id"] != ignorar_id for a in dados.alunos)
        if repetido:
            print("Já existe um aluno com esse CPF.")
        else:
            return cpf


def cadastrar_aluno():
    utils.cabecalho("CADASTRAR ALUNO")
    nome = utils.ler_texto("Nome", minimo=3)
    cpf = _pedir_cpf_unico()
    idade = utils.ler_inteiro("Idade (14 a 90)", 14, 90)
    modalidade = utils.ler_opcao("Modalidade:", dados.MODALIDADES)
    nivel = utils.ler_opcao("Nível:", dados.NIVEIS)
    aluno = {"id": dados.proximo_id(dados.alunos), "nome": nome, "cpf": cpf, "idade": idade,
             "modalidade": modalidade, "nivel": nivel, "ativo": True}
    dados.alunos.append(aluno)
    print(f"\nAluno cadastrado com sucesso! ID {aluno['id']}.")


def listar_alunos():
    utils.cabecalho("LISTA DE ALUNOS")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    for a in dados.alunos:
        exibir_aluno(a)
    print(f"\nTotal: {len(dados.alunos)} aluno(s).")


def consultar_aluno():
    utils.cabecalho("CONSULTAR ALUNO")
    termo = utils.ler_texto("Digite o ID ou parte do nome").lower()
    if termo.isdigit():
        encontrados = [a for a in dados.alunos if a["id"] == int(termo)]
    else:
        encontrados = [a for a in dados.alunos if termo in a["nome"].lower()]
    if not encontrados:
        print("Nenhum aluno encontrado.")
        return
    for a in encontrados:
        exibir_aluno(a)


def alterar_aluno():
    utils.cabecalho("ALTERAR ALUNO")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    aluno = dados.buscar_por_id(dados.alunos, utils.ler_inteiro("ID do aluno", 1, 999999))
    if aluno is None:
        print("Aluno não encontrado.")
        return
    exibir_aluno(aluno)
    print("\nPressione Enter para manter o valor atual.")
    nome = utils.ler_texto("Nome", minimo=3, atual=aluno["nome"])
    cpf = _pedir_cpf_unico(ignorar_id=aluno["id"], atual=aluno["cpf"])
    idade = utils.ler_inteiro("Idade (14 a 90)", 14, 90, atual=aluno["idade"])
    modalidade = utils.ler_opcao("Modalidade:", dados.MODALIDADES, atual=aluno["modalidade"])
    nivel = utils.ler_opcao("Nível:", dados.NIVEIS, atual=aluno["nivel"])
    status = utils.ler_opcao("Status:", ["Ativo", "Inativo"],
                             atual="Ativo" if aluno["ativo"] else "Inativo")

    # Regra de negócio: com treinos montados, modalidade e nível não podem
    # tornar os exercícios já prescritos incompatíveis com o aluno.
    if _tem_treinos(aluno["id"]):
        baixou_nivel = dados.NIVEIS.index(nivel) < dados.NIVEIS.index(aluno["nivel"])
        if modalidade != aluno["modalidade"] or baixou_nivel:
            print("\nAviso: o aluno possui treinos. Modalidade e nível não foram alterados "
                  "(exclua os treinos antes, se precisar mudar).")
            modalidade, nivel = aluno["modalidade"], aluno["nivel"]

    aluno.update({"nome": nome, "cpf": cpf, "idade": idade, "modalidade": modalidade,
                  "nivel": nivel, "ativo": status == "Ativo"})
    print("\nAluno alterado com sucesso!")


def excluir_aluno():
    utils.cabecalho("EXCLUIR ALUNO")
    if not dados.alunos:
        print("Nenhum aluno cadastrado.")
        return
    aluno = dados.buscar_por_id(dados.alunos, utils.ler_inteiro("ID do aluno", 1, 999999))
    if aluno is None:
        print("Aluno não encontrado.")
        return
    exibir_aluno(aluno)
    if _tem_treinos(aluno["id"]):
        print("\nNão é possível excluir: o aluno possui treinos cadastrados. "
              "Exclua os treinos primeiro ou marque o aluno como Inativo.")
        return
    if utils.confirmar("Confirma a exclusão?"):
        dados.alunos.remove(aluno)
        print("Aluno excluído.")
    else:
        print("Operação cancelada.")


def menu_alunos():
    acoes = {"1": cadastrar_aluno, "2": listar_alunos, "3": consultar_aluno,
             "4": alterar_aluno, "5": excluir_aluno}
    while True:
        utils.cabecalho("GERENCIAR ALUNOS")
        print("1 - Cadastrar aluno\n2 - Listar alunos\n3 - Consultar aluno\n"
              "4 - Alterar aluno\n5 - Excluir aluno\n0 - Voltar")
        print(utils.LINHA)
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            return
        if opcao in acoes:
            acoes[opcao]()
            utils.pausar()
        else:
            print("Opção inválida.")