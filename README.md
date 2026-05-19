# Python Text Encryptor CLI

A command-line text encryption tool developed with Python, focused on string manipulation, code organization, and programming best practices.

---

## About the Project

This project allows users to encrypt messages from a text file using different classic transformation methods.

The system reads a message from a file (`mensagem.txt`), applies the encryption method selected by the user, and saves the result into a new file.

---

## Features

* Message inversion (words and order)
* Letter shifting (Caesar Cipher)
* Character substitution (rotated alphabet)
* `.txt` file reading and writing
* Interactive terminal interface (CLI)

---

## Technologies Used

* Python 3
* File manipulation
* Control structures and functions
* Standard library (`string`)

---

## Project Structure

```bash
project/
 ├── main.py          # Main interface (menu)
 ├── crypto.py        # Encryption logic
 ├── file_handler.py  # File reading and writing
 └── mensagem.txt     # Input file
```

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/python-text-encryptor-cli.git

cd python-text-encryptor-cli
```

---

### 2. Create the input file

Create a file named:

```text
mensagem.txt
```

Example content:

```text
hello world this is a test
```

---

### 3. Run the program

```bash
python main.py
```

---

## How It Works

1. The program reads the content of `mensagem.txt`
2. Displays a menu with encryption options
3. The user selects the desired method
4. The result is automatically saved into a new file:

* `mensagem_invertida.txt`
* `mensagem_deslocada.txt`
* `mensagem_substituida.txt`

---

## Learning Goals

This project was developed to practice:

* Code organization across multiple files
* Separation of responsibilities
* String manipulation
* Python project structuring

---

## Author

Developed by Danyel França
