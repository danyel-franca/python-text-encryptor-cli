def ler_mensagem(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            return f.read().split()
    except FileNotFoundError:
        print("Arquivo não encontrado!")
        return []


def salvar_mensagem(nome_arquivo, lista):
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write(" ".join(lista))