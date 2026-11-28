"""Funções auxiliares de entrada, validação e exibição no terminal."""

LARGURA = 42
LINHA = "=" * LARGURA


def cabecalho(titulo, subtitulo=""):
    print("\n" + LINHA)
    print(titulo.center(LARGURA))
    if subtitulo:
        print(subtitulo.center(LARGURA))
    print(LINHA)


def pausar():
    input("\nPressione Enter para continuar...")


def confirmar(mensagem):
    """Pergunta s/n e retorna True para 's'."""
    while True:
        r = input(f"{mensagem} (s/n): ").strip().lower()
        if r in ("s", "n"):
            return r == "s"
        print("Digite apenas 's' ou 'n'.")


def ler_texto(mensagem, minimo=1, maximo=60, atual=None):
    """Lê um texto com tamanho validado. Se 'atual' for dado, Enter mantém o valor."""
    sufixo = f" [Enter mantém '{atual}']" if atual is not None else ""
    while True:
        valor = input(f"{mensagem}{sufixo}: ").strip()
        if valor == "" and atual is not None:
            return atual
        if len(valor) < minimo:
            print(f"Valor inválido: mínimo de {minimo} caractere(s).")
        elif len(valor) > maximo:
            print(f"Valor inválido: máximo de {maximo} caracteres.")
        else:
            return valor


def ler_inteiro(mensagem, minimo, maximo, atual=None):
    sufixo = f" [Enter mantém {atual}]" if atual is not None else ""
    while True:
        valor = input(f"{mensagem}{sufixo}: ").strip()
        if valor == "" and atual is not None:
            return atual
        try:
            numero = int(valor)
        except ValueError:
            print("Digite um número inteiro.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"O valor deve estar entre {minimo} e {maximo}.")


def ler_decimal(mensagem, minimo, maximo, atual=None):
    sufixo = f" [Enter mantém {atual}]" if atual is not None else ""
    while True:
        valor = input(f"{mensagem}{sufixo}: ").strip().replace(",", ".")
        if valor == "" and atual is not None:
            return atual
        try:
            numero = float(valor)
        except ValueError:
            print("Digite um número (ex.: 12.5).")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"O valor deve estar entre {minimo} e {maximo}.")


def ler_opcao(mensagem, opcoes, atual=None):
    """Mostra uma lista numerada e devolve a opção escolhida."""
    print(mensagem)
    for i, opcao in enumerate(opcoes, start=1):
        print(f"  {i} - {opcao}")
    sufixo = f" [Enter mantém '{atual}']" if atual is not None else ""
    while True:
        valor = input(f"Escolha{sufixo}: ").strip()
        if valor == "" and atual is not None:
            return atual
        if valor.isdigit() and 1 <= int(valor) <= len(opcoes):
            return opcoes[int(valor) - 1]
        print("Opção inválida.")


def ler_cpf(mensagem, atual=None):
    """Lê um CPF (somente números, 11 dígitos, não pode ter todos os dígitos iguais)."""
    sufixo = f" [Enter mantém {formatar_cpf(atual)}]" if atual is not None else ""
    while True:
        bruto = input(f"{mensagem}{sufixo}: ").strip()
        if bruto == "" and atual is not None:
            return atual
        cpf = "".join(c for c in bruto if c.isdigit())
        if len(cpf) != 11 or cpf == cpf[0] * 11:
            print("CPF inválido: informe 11 dígitos (não pode ter todos iguais).")
        else:
            return cpf


def formatar_cpf(cpf):
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"