"""Relatórios gerenciais do sistema."""

from . import dados, treinos, utils


def exercicios_por_modalidade():
    utils.cabecalho("EXERCÍCIOS POR MODALIDADE")
    for m in dados.MODALIDADES:
        qtd = sum(1 for e in dados.exercicios if e["modalidade"] == m)
        print(f"{m:<24} {qtd}")


def alunos_por_modalidade_nivel():
    utils.cabecalho("ALUNOS POR MODALIDADE E NÍVEL")
    for m in dados.MODALIDADES:
        print(f"\n{m}")
        for n in dados.NIVEIS:
            qtd = sum(1 for a in dados.alunos if a["modalidade"] == m and a["nivel"] == n)
            print(f"  {n:<16} {qtd}")


def ranking_exercicios():
    utils.cabecalho("EXERCÍCIOS MAIS PRESCRITOS")
    contagem = {}
    for t in dados.treinos:
        for item in t["itens"]:
            contagem[item["exercicio_id"]] = contagem.get(item["exercicio_id"], 0) + 1
    if not contagem:
        print("Nenhum treino cadastrado.")
        return
    ranking = sorted(contagem.items(), key=lambda par: par[1], reverse=True)
    for posicao, (ex_id, qtd) in enumerate(ranking, start=1):
        ex = dados.buscar_por_id(dados.exercicios, ex_id)
        print(f"{posicao}º {ex['nome']:<32} {qtd} treino(s)")


def alunos_sem_treino():
    utils.cabecalho("ALUNOS ATIVOS SEM TREINO")
    com_treino = {t["aluno_id"] for t in dados.treinos}
    pendentes = [a for a in dados.alunos if a["ativo"] and a["id"] not in com_treino]
    if not pendentes:
        print("Todos os alunos ativos possuem treino.")
        return
    for a in pendentes:
        print(f"[{a['id']}] {a['nome']} ({a['modalidade']}, {a['nivel']})")


def ficha_aluno():
    utils.cabecalho("FICHA SEMANAL DO ALUNO")
    aluno = treinos.escolher_aluno()
    if aluno is None:
        return
    lista = [t for t in dados.treinos if t["aluno_id"] == aluno["id"]]
    if not lista:
        print(f"{aluno['nome']} ainda não possui treinos.")
        return
    for t in sorted(lista, key=lambda t: dados.DIAS.index(t["dia"])):
        treinos.exibir_treino(t)
    total = sum(len(t["itens"]) for t in lista)
    print(f"\nResumo: {len(lista)} dia(s) de treino, {total} exercício(s) na semana.")


def menu_relatorios():
    acoes = {"1": exercicios_por_modalidade, "2": alunos_por_modalidade_nivel,
             "3": ranking_exercicios, "4": alunos_sem_treino, "5": ficha_aluno}
    while True:
        utils.cabecalho("RELATÓRIOS")
        print("1 - Exercícios por modalidade\n2 - Alunos por modalidade e nível\n"
              "3 - Exercícios mais prescritos\n4 - Alunos ativos sem treino\n"
              "5 - Ficha semanal de um aluno\n0 - Voltar")
        print(utils.LINHA)
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            return
        if opcao in acoes:
            acoes[opcao]()
            utils.pausar()
            
        else:
            print("Opção inválida.")