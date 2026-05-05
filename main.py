from crypto import inverter_mensagem, deslocamento_letras, substituicao
from file_handler import ler_mensagem, salvar_mensagem


def menu():
    mensagem = ler_mensagem("mensagem.txt")

    if not mensagem:
        return

    while True:
        print("\n=== CRIPTOGRAFADOR ===")
        print("1 - Inverter mensagem")
        print("2 - Deslocamento de letras")
        print("3 - Substituição")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            resultado = inverter_mensagem(mensagem)
            salvar_mensagem("mensagem_invertida.txt", resultado)
            print("Mensagem salva!")

        elif opcao == "2":
            try:
                deslocamento = int(input("Digite o deslocamento: "))
                resultado = deslocamento_letras(mensagem, deslocamento)
                salvar_mensagem("mensagem_deslocada.txt", resultado)
                print("Mensagem salva!")
            except ValueError:
                print("Digite um número válido!")

        elif opcao == "3":
            resultado = substituicao(mensagem)
            salvar_mensagem("mensagem_substituida.txt", resultado)
            print("Mensagem salva!")

        elif opcao == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()