# id_aluno,nome, idade, ano_serie, nota

import csv
#path lib para salvar o csv em uma pasta o csv em uma pasta/caminho
from pathlib import Path

#arquivo do csv
ARQUIVO = Path("dados_escola.csv")
# campos dos nossos arquivos 
CAMPOS = ["ID_Aluno", "nome", "idade", "ano_serie", "nota"]

#sistema que vai executar ao iniciar 
def carregar_arquivo():
    """Carregar o arquivo existente"""
    if not ARQUIVO.exists(): #verificar se o arquivo NÃo existe
        return [], 1 # lista vazia
    # significa que o arquivo existe
    with ARQUIVO.open(newline="", encoding="utf-8") as arquivo:
        # leitor, ler o arquivo csv existente 
        leitor = csv.DictReader(arquivo)
        # capturar os dados, transformar em lista
        dados = list(leitor)
    return dados, len(dados) + 1
def salvar(dados):
    """salvar os dados no csv"""
    with ARQUIVO.open("w", newline="", encoding="utf-8") as arquivo:
        # com o arquivo aberto 
        escritor = csv.DictWriter(arquivo,fieldnames=CAMPOS)
        escritor.writeheader()
        # escrevendo dados no arquivo
        escritor.writerows(dados)
def main():
    dados, proximo_id = carregar_arquivo()
    print("Arquivo: ", ARQUIVO.resolve())
    print("Campo: ", CAMPOS)


    print("Para parar o sistema, deixe o nome em branco e pressione enter....")

    while True:
        nome = input("nome: ")
        if nome == "":
            break
    idade = input("idade: ")
    serie = input("Serie: ")
    nota = input("Nota (0- 10): ")

    #criar o objeto para ser salvo 
    registro  = {
        "ID_Aluno": str(proximo_id),
        "nome": nome,
        "idade": idade,
        "ano_serie": serie,
        "nota": nota
    }
    dados.append(registro)
    proximo_id += 1
    print("Adicionado com sucesso")
    salvar(dados)
    print("Dados salvos com sucesso! em:", ARQUIVO.resolve())

if __name__ == "__main__":
    main()


