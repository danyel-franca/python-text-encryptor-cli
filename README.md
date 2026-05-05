# Python Text Encryptor CLI

Ferramenta de criptografia de texto em linha de comando desenvolvida com **Python**, focada em manipulação de strings, organização de código e boas práticas de programação.

---

## Sobre o projeto

Este projeto permite criptografar mensagens a partir de um arquivo de texto utilizando diferentes métodos clássicos de transformação.

O sistema lê uma mensagem de um arquivo (`mensagem.txt`), aplica o método escolhido pelo usuário e salva o resultado em um novo arquivo.

---

## Funcionalidades

* Inversão de mensagem (palavras e ordem)
* Deslocamento de letras (Cifra de César)
* Substituição de caracteres (alfabeto rotacionado)
* Leitura e escrita de arquivos `.txt`
* Interface interativa via terminal (CLI)

---

## Tecnologias utilizadas

* Python 3
* Manipulação de arquivos
* Estruturas de controle e funções
* Biblioteca padrão (`string`)

---

## Estrutura do projeto

```
projeto/
 ├── main.py          # Interface principal (menu)
 ├── crypto.py        # Lógica de criptografia
 ├── file_handler.py  # Leitura e escrita de arquivos
 └── mensagem.txt     # Arquivo de entrada
```

---

## Como executar

### 1. Clone o repositório

```
git clone https://github.com/seu-usuario/python-text-encryptor-cli.git
cd python-text-encryptor-cli
```

---

### 2. Crie o arquivo de entrada

Crie um arquivo chamado:

```
mensagem.txt
```

Exemplo de conteúdo:

```
ola mundo isso é um teste
```

---

### 3. Execute o programa

```
python main.py
```

---

## Como funciona

1. O programa lê o conteúdo de `mensagem.txt`
2. Exibe um menu com opções de criptografia
3. O usuário escolhe o método
4. O resultado é salvo automaticamente em um novo arquivo:

* `mensagem_invertida.txt`
* `mensagem_deslocada.txt`
* `mensagem_substituida.txt`

---

## Objetivo

Este projeto foi desenvolvido com o objetivo de praticar:

* Organização de código em múltiplos arquivos
* Separação de responsabilidades
* Manipulação de strings
* Estruturação de projetos Python

---

## Autor

Desenvolvido por **Danyel França**
