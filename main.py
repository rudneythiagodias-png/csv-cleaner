import csv
import os
import tkinter as tk
from tkinter import filedialog, messagebox


def limpar_csv(arquivo_entrada, arquivo_saida):
    try:
        with open(arquivo_entrada, "r", encoding="utf-8-sig", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)

            if not leitor.fieldnames:
                raise ValueError("O arquivo CSV não possui cabeçalho.")

            linhas = list(leitor)

        linhas_limpas = []
        registros_vistos = set()

        for linha in linhas:
            linha_limpa = {
                chave.strip(): (valor or "").strip()
                for chave, valor in linha.items()
            }

            registro = tuple(linha_limpa.items())

            if registro not in registros_vistos:
                registros_vistos.add(registro)
                linhas_limpas.append(linha_limpa)

        with open(arquivo_saida, "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.DictWriter(
                arquivo,
                fieldnames=leitor.fieldnames
            )

            escritor.writeheader()
            escritor.writerows(linhas_limpas)

        duplicados = len(linhas) - len(linhas_limpas)

        messagebox.showinfo(
            "CSV Cleaner",
            f"Arquivo processado com sucesso!\n\n"
            f"Registros originais: {len(linhas)}\n"
            f"Registros finais: {len(linhas_limpas)}\n"
            f"Duplicados removidos: {duplicados}\n\n"
            f"Arquivo salvo em:\n{arquivo_saida}"
        )

    except Exception as erro:
        messagebox.showerror(
            "Erro",
            f"Não foi possível processar o arquivo.\n\n{erro}"
        )


def selecionar_csv():
    arquivo_entrada = filedialog.askopenfilename(
        title="Selecione o arquivo CSV",
        filetypes=[("Arquivos CSV", "*.csv")]
    )

    if not arquivo_entrada:
        return

    pasta = os.path.dirname(arquivo_entrada)
    nome = os.path.splitext(os.path.basename(arquivo_entrada))[0]

    arquivo_saida = os.path.join(
        pasta,
        f"{nome}_limpo.csv"
    )

    limpar_csv(arquivo_entrada, arquivo_saida)


janela = tk.Tk()
janela.title("CSV Cleaner")
janela.geometry("500x320")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="CSV CLEANER",
    font=("Arial", 24, "bold")
)
titulo.pack(pady=(35, 10))

subtitulo = tk.Label(
    janela,
    text="Limpe seus arquivos CSV em poucos cliques",
    font=("Arial", 11)
)
subtitulo.pack(pady=(0, 30))

botao = tk.Button(
    janela,
    text="SELECIONAR CSV",
    command=selecionar_csv,
    font=("Arial", 13, "bold"),
    width=25,
    height=2
)
botao.pack()

rodape = tk.Label(
    janela,
    text="CSV Cleaner • Python",
    font=("Arial", 9)
)
rodape.pack(side="bottom", pady=15)

janela.mainloop()