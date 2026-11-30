"""NassauFit - Sistema de Gestão de Exercícios (terminal).

Execute com:  python app.py
"""

from modulos import alunos, dados, exercicios, relatorios, treinos, utils


def carregar_exemplos():
    if dados.carregar_exemplos():
        print("Dados de exemplo carregados (4 alunos, 14 exercícios, 2 treinos).")
    else:
        print("Já existem dados em memória. Exemplos não carregados para evitar duplicidade.")


def main():
    acoes = {"1": alunos.menu_alunos, "2": exercicios.menu_exercicios,
             "3": treinos.menu_treinos, "4": relatorios.menu_relatorios}
    while True:
        utils.cabecalho("NASSAUFIT", "Gestão de Exercícios Físicos")
        print("MENU PRINCIPAL")
        print("1 - Gerenciar Alunos")
        print("2 - Gerenciar Exercícios")
        print("3 - Gerenciar Treinos")
        print("4 - Relatórios")
        print("5 - Carregar dados de exemplo")
        print("0 - Sair do Sistema")
        print(utils.LINHA)
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "0":
            print("\nEncerrando o sistema. Bons treinos!")
            break
        if opcao == "5":
            carregar_exemplos()
            utils.pausar()
        elif opcao in acoes:
            acoes[opcao]()
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()