import tkinter as tk
from tkinter import messagebox

# MINHA LÓGICA DE CRIPTOGRAFIA


alfabeto = "abcdefghijklmnopqrstuvwxyz1234567890 "
move_esq = 2
move_dir = 5
mapa_indices = {c: i for i, c in enumerate(alfabeto)}

def is_alphabet_accepted(text):
    """
    Aceita apenas caracteres presentes no alfabeto definido.
    """
    for char in text:
        if char not in alfabeto:
            return False
    return True


def eh_vogal(caracter):
    return caracter in {"a", "e", "i", "o", "u"}


def deslocar_vogais(texto, direcao=1):
    index_vogais = []
    saida = ""

    for c in texto:
        if eh_vogal(c):
            index_vogais.append(c)

    if len(index_vogais) <= 1:
        return texto

    if direcao == 1:
        item = index_vogais.pop()
        index_vogais.insert(0, item)
    else:
        item = index_vogais.pop(0)
        index_vogais.append(item)

    for c in texto:
        if eh_vogal(c):
            saida += index_vogais.pop(0)
        else:
            saida += c

    return saida


def criptografar(texto):
    saida = ""
    tamanho_alfabeto = len(alfabeto)

    texto = texto.lower()
    texto_deslocado = deslocar_vogais(texto)

    for i, c in enumerate(texto_deslocado):
        index_c = mapa_indices[c]

        index_letra_1 = (index_c - move_esq - i) % tamanho_alfabeto
        index_letra_2 = (index_c + move_dir + i) % tamanho_alfabeto

        letra_1 = alfabeto[index_letra_1]
        letra_2 = alfabeto[index_letra_2]

        saida += letra_1 + letra_2

    return saida


def descriptografar(texto):
    saida = ""
    tamanho_alfabeto = len(alfabeto)

    for bloco_index, i in enumerate(range(0, len(texto), 2)):
        letra_1 = texto[i]
        letra_2 = texto[i+1]

        index_letra_1 = mapa_indices[letra_1]
        index_c = (index_letra_1 + move_esq + bloco_index) % tamanho_alfabeto

        index_letra_2 = (index_c + move_dir + bloco_index) % tamanho_alfabeto
        esperado = alfabeto[index_letra_2]

        if esperado != letra_2:
            messagebox.showerror("Erro", "Texto inválido para esta cifra!")
            return ""

        letra_original = alfabeto[index_c]
        saida += letra_original

    texto_final = deslocar_vogais(saida, direcao=-1)
    return texto_final


# INTERFACE GRÁFICA

def encrypt():
    text = entry_text.get()

    if not is_alphabet_accepted(text.lower()):
        messagebox.showerror("Erro", "Use apenas letras minúsculas, números e espaço.")
        return

    enc_text = criptografar(text)
    encrypted_text.set(enc_text)


def decrypt():
    text = entry_text.get()

    if len(text) % 2 != 0:
        messagebox.showerror("Erro", "Texto criptografado inválido.")
        return

    dec_text = descriptografar(text)
    decrypted_text.set(dec_text)


root = tk.Tk()
root.title("Minha Criptografia Super Secreta")

tk.Label(root, text="Texto:").grid(row=0, column=0, padx=10, pady=5)
entry_text = tk.Entry(root, width=40)
entry_text.grid(row=0, column=1, padx=10, pady=5)

tk.Button(root, text="Criptografar", command=encrypt).grid(row=2, column=0, padx=10, pady=5)
tk.Button(root, text="Descriptografar", command=decrypt).grid(row=2, column=1, padx=10, pady=5)

encrypted_text = tk.StringVar()
decrypted_text = tk.StringVar()

tk.Label(root, text="Texto Criptografado:").grid(row=3, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=encrypted_text, width=40, state='readonly').grid(row=3, column=1, padx=10, pady=5)

tk.Label(root, text="Texto Descriptografado:").grid(row=4, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=decrypted_text, width=40, state='readonly').grid(row=4, column=1, padx=10, pady=5)

root.mainloop()