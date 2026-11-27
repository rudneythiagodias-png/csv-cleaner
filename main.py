import csv


def limpar_csv(arquivo_entrada, arquivo_saida):
    with open(arquivo_entrada, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        linhas = list(leitor)

    linhas_limpas = []
    registros_vistos = set()

    for linha in linhas:
        linha_limpa = {
            chave.strip(): valor.strip()
            for chave, valor in linha.items()
        }

        registro = tuple(linha_limpa.items())

        if registro not in registros_vistos:
            registros_vistos.add(registro)
            linhas_limpas.append(linha_limpa)

    with open(arquivo_saida, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(
            arquivo,
            fieldnames=linhas_limpas[0].keys()
        )

        escritor.writeheader()
        escritor.writerows(linhas_limpas)

    print("Arquivo processado com sucesso!")
    print(f"Registros originais: {len(linhas)}")
    print(f"Registros finais: {len(linhas_limpas)}")
    print(f"Duplicados removidos: {len(linhas) - len(linhas_limpas)}")


if __name__ == "__main__":
    limpar_csv("dados.csv", "dados_limpos.csv")
    