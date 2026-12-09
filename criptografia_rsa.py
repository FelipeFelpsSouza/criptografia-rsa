import tkinter as tk
from tkinter import messagebox
import random



def mdc(a, b):
    while b:
        a, b = b, a % b
    return a


def inverso_modular(e, phi):
    t, novo_t = 0, 1
    r, novo_r = phi, e

    while novo_r != 0:
        q = r // novo_r
        t, novo_t = novo_t, t - q * novo_t
        r, novo_r = novo_r, r - q * novo_r

    if t < 0:
        t += phi

    return t


def eh_primo(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def gerar_primo():
    while True:
        num = random.randint(100, 300)
        if eh_primo(num):
            return num


def gerar_chaves():
    p = gerar_primo()
    q = gerar_primo()

    while q == p:
        q = gerar_primo()

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537

    while mdc(e, phi) != 1:
        e += 2

    d = inverso_modular(e, phi)

    return (e, n), (d, n)


chave_publica, chave_privada = gerar_chaves()


def criptografar_texto(texto):
    e, n = chave_publica
    return [str(pow(ord(c), e, n)) for c in texto]


def descriptografar_texto(texto):
    d, n = chave_privada
    numeros = [int(x.strip()) for x in texto.split(",")]
    return "".join(chr(pow(num, d, n)) for num in numeros)



def limpar_tela():
    for widget in janela.winfo_children():
        widget.destroy()


def criar_texto(master, h=6):
    return tk.Text(
        master,
        height=h,
        bg="#081f17",
        fg="white",
        insertbackground="white",
        font=("Arial", 11),
        relief="flat",
        padx=10,
        pady=10
    )


def criar_botao(master, texto, comando, cor="#0f8f4d"):
    return tk.Button(
        master,
        text=texto,
        command=comando,
        bg=cor,
        fg="white",
        activebackground="#12b85f",
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=8
    )



def tela_apresentacao():
    limpar_tela()
    janela.configure(bg="#052d1d")

    frame = tk.Frame(janela, bg="#052d1d")
    frame.pack(expand=True)

    try:
        img = tk.PhotoImage(file="logo.png")
        img = img.subsample(4, 4)
        janela.img = img

        tk.Label(frame, image=img, bg="#052d1d").pack(pady=15)

    except:
        tk.Label(
            frame,
            text="FACULDADE VANGUARDA",
            bg="#052d1d",
            fg="white",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

    tk.Label(
        frame,
        text="Bem-vindos ao sistema\nde criptografia RSA",
        bg="#052d1d",
        fg="white",
        font=("Arial", 20, "bold"),
        justify="center"
    ).pack(pady=10)

    tk.Button(
        frame,
        text="Entrar",
        command=tela_criptografia,
        bg="#0b4f33",
        fg="white",
        font=("Arial", 18, "bold"),
        width=15,
        height=1
    ).pack(pady=20)



def tela_base(modo):
    limpar_tela()

    topo = tk.Frame(janela, bg="#063d27")
    topo.pack(fill="x")

    tk.Label(
        topo,
        text="CRIPTOGRAFIA",
        bg="#063d27",
        fg="white",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    corpo = tk.Frame(janela, bg="#031f14")
    corpo.pack(fill="both", expand=True, padx=10, pady=10)

    lateral = tk.Frame(corpo, bg="#063d27", width=180)
    lateral.pack(side="left", fill="y")
    lateral.pack_propagate(False)

    try:
        img = tk.PhotoImage(file="logo.png")
        img = img.subsample(5, 5)
        janela.img = img
        tk.Label(lateral, image=img, bg="#063d27").pack(expand=True)
    except:
        pass

    principal = tk.Frame(corpo, bg="#073820")
    principal.pack(side="left", fill="both", expand=True, padx=10)

    abas = tk.Frame(principal, bg="#031f14")
    abas.pack(fill="x")

    tk.Button(
        abas,
        text="Criptografar",
        command=tela_criptografia,
        bg="#16864f" if modo == "c" else "#052d1d",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat"
    ).pack(side="left", expand=True, fill="x")

    tk.Button(
        abas,
        text="Descriptografar",
        command=tela_descriptografia,
        bg="#16864f" if modo == "d" else "#052d1d",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat"
    ).pack(side="left", expand=True, fill="x")

    conteudo = tk.Frame(principal, bg="#073820")
    conteudo.pack(fill="both", expand=True, padx=15, pady=15)

    return conteudo



def tela_criptografia():
    c = tela_base("c")

    tk.Label(
        c,
        text="ENTRADA (Texto Simples)",
        bg="#073820",
        fg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w")

    
    frame_entrada = tk.Frame(c, bg="#073820")
    frame_entrada.pack(fill="x", pady=5)

    entrada = criar_texto(frame_entrada)
    entrada.pack(fill="x")

    tk.Label(
        c,
        text="SAÍDA (Texto Criptografado)",
        bg="#073820",
        fg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w")

    frame_saida = tk.Frame(c, bg="#073820")
    frame_saida.pack(fill="x", pady=5)

    saida = criar_texto(frame_saida)
    saida.pack(fill="x")

    tk.Label(
        c,
        text=f"Chave pública: {chave_publica}",
        bg="#073820",
        fg="lightgreen"
    ).pack(pady=5)

    def acao_criptografar():
        txt = entrada.get("1.0", tk.END).strip()

        if not txt:
            messagebox.showwarning("Aviso", "Digite um texto para criptografar.")
            return

        resultado = criptografar_texto(txt)

        saida.delete("1.0", tk.END)
        saida.insert("1.0", ", ".join(resultado))

    def copiar_texto():
        texto = saida.get("1.0", tk.END).strip()

        if not texto:
            messagebox.showwarning("Aviso", "Nada para copiar.")
            return

        janela.clipboard_clear()
        janela.clipboard_append(texto)
        messagebox.showinfo("Copiado", "Texto copiado com sucesso!")

    def acao_limpar():
        entrada.delete("1.0", tk.END)
        saida.delete("1.0", tk.END)

    botoes = tk.Frame(c, bg="#073820")
    botoes.pack(pady=10)

    criar_botao(botoes, "Criptografar", acao_criptografar).pack(side="left", padx=5)
    tk.Button(frame_saida,text="📋",command=copiar_texto,bg="#0f8f4d",fg="white",font=("Arial", 10, "bold"),relief="flat",cursor="hand2").place(relx=0.97, rely=0.08, anchor="ne")
    criar_botao(botoes, "Limpar tela", acao_limpar, "#16864f").pack(side="left", padx=5)
    criar_botao(janela, "Sair", janela.destroy, "#031f14").place(relx=0.98, rely=0.95, anchor="se")



def tela_descriptografia():
    c = tela_base("d")

    tk.Label(
        c,
        text="ENTRADA (Texto Criptografado)",
        bg="#073820",
        fg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w")

    frame_entrada = tk.Frame(c, bg="#073820")
    frame_entrada.pack(fill="x", pady=5)

    entrada = criar_texto(frame_entrada)
    entrada.pack(fill="x")

    tk.Label(
        c,
        text="SAÍDA (Texto Simples)",
        bg="#073820",
        fg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w")

    saida = criar_texto(c)
    saida.pack(fill="x", pady=5)

    tk.Label(
        c,
        text=f"Chave pública: {chave_publica}",
        bg="#073820",
        fg="lightgreen"
    ).pack(pady=5)

    def acao_descriptografar():
        try:
            txt = entrada.get("1.0", tk.END).strip()

            if not txt:
                messagebox.showwarning("Aviso", "Cole o texto criptografado.")
                return

            resultado = descriptografar_texto(txt)

            saida.delete("1.0", tk.END)
            saida.insert("1.0", resultado)

        except:
            messagebox.showerror("Erro", "Formato inválido.")

    def acao_limpar():
        entrada.delete("1.0", tk.END)
        saida.delete("1.0", tk.END)

    def colar_texto():
        try:
            texto = janela.clipboard_get()
            entrada.delete("1.0", tk.END)
            entrada.insert("1.0", texto)
        except:
            messagebox.showerror("Erro", "Nada para colar.")

    botoes = tk.Frame(c, bg="#073820")
    botoes.pack(pady=10)

    criar_botao(botoes, "Descriptografar", acao_descriptografar).pack(side="left", padx=5)
    tk.Button(frame_entrada,text="📥",command=colar_texto,bg="#0f8f4d",fg="white",font=("Arial", 10, "bold"),relief="flat",cursor="hand2").place(relx=0.97, rely=0.08, anchor="ne")
    criar_botao(botoes, "Limpar tela", acao_limpar, "#16864f").pack(side="left", padx=5)
    criar_botao(janela, "Sair", janela.destroy, "#031f14").place(relx=0.98, rely=0.95, anchor="se")



janela = tk.Tk()
janela.title("Criptografia")
janela.geometry("900x600")
janela.configure(bg="#031f14")
janela.resizable(True, True)

tela_apresentacao()

janela.mainloop()
