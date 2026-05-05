import string

def inverter_mensagem(mensagem):
    return [palavra[::-1] for palavra in mensagem[::-1]]


def deslocamento_letras(mensagem, deslocamento):
    resultado = []

    for palavra in mensagem:
        nova_palavra = ""
        for letra in palavra:
            if letra.isalpha():
                base = ord('a') if letra.islower() else ord('A')
                nova_letra = chr((ord(letra) - base + deslocamento) % 26 + base)
                nova_palavra += nova_letra
            else:
                nova_palavra += letra
        resultado.append(nova_palavra)

    return resultado


def substituicao(mensagem):
    alfabeto = string.ascii_uppercase
    substituto = alfabeto[3:] + alfabeto[:3]

    resultado = []

    for palavra in mensagem:
        nova_palavra = ""
        for letra in palavra:
            if letra.upper() in alfabeto:
                index = alfabeto.index(letra.upper())
                nova_letra = substituto[index]
                nova_palavra += nova_letra
            else:
                nova_palavra += letra
        resultado.append(nova_palavra)

    return resultado