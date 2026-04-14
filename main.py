"""
Atividade 1 - Implementação com arquivos
Manipulação de csv, conversão para estruturas em memória e exportação para .txt
"""
import pandas as pd #biblioteca para leitura do csv

#leitura do arquivo CSV e criação da lista de dicionário de cada discente
def csv_para_lista(nome_arquivo):
    planilha = pd.read_csv(nome_arquivo)
    lista_alunos = []

    # Itera em cima de cada linha, pegando as colunas
    for _, linha in planilha.iterrows():
        aluno_dict = {
            "matricula": linha["matricula"],
            "nome_discente": linha["nome_discente"],
            "ano_ingresso": linha["ano_ingresso"],
            "periodo_ingresso": linha["periodo_ingresso"],
            "tipo_discente": linha["tipo_discente"],
            "status_discente": linha["status_discente"],
            "nivel_ensino": linha["nivel_ensino"],
            "nome_curso": linha["nome_curso"],
            "modalidade_educacao": linha["modalidade_educacao"],
            "nome_unidade": linha["nome_unidade"],
            "nome_unidade_gestora": linha["nome_unidade_gestora"]
        }
        lista_alunos.append(aluno_dict)

    return lista_alunos

#formatação dos dados do dicionário de um discente
def formatar_dados_discente(aluno):
    texto = (
        f"Matrícula: {aluno['matricula']}\n"
        f"Nome: {aluno['nome_discente']}\n"
        f"Ano de Ingresso: {aluno['ano_ingresso']}\n"
        f"Período de Ingresso: {aluno['periodo_ingresso']}\n"
        f"Tipo: {aluno['tipo_discente']}\n"
        f"Status: {aluno['status_discente']}\n"
        f"Nível de Ensino: {aluno['nivel_ensino']}\n"
        f"Curso: {aluno['nome_curso']}\n"
        f"Modalidade: {aluno['modalidade_educacao']}\n"
        f"Unidade: {aluno['nome_unidade']}\n"
        f"Unidade Gestora: {aluno['nome_unidade_gestora']}\n"
        + ("-" * 40) #separação dos registros
    )
    return texto

def mostrar_um_aluno(lista_alunos, nome):
    for aluno in lista_alunos:
        if aluno['nome_discente'].lower() == nome.lower():
            print(formatar_dados_discente(aluno))
            return
    
    print("Aluno não encontrado!")

#impressão da lista de discentes no console
def apresentar_lista(lista_alunos):
    print("\n=== DADOS DOS DISCENTES ===")
    for aluno in lista_alunos:
        print(formatar_dados_discente(aluno))

#escrita dos dados dos discentes em um arquivo txt
def salvar_lista_em_txt(lista_alunos, nome_arquivo_saida):
    with open(nome_arquivo_saida, 'w', encoding='utf-8') as arquivo:
        for aluno in lista_alunos:
            texto_formatado = formatar_dados_discente(aluno)
            arquivo.write(texto_formatado + "\n")

""" Função principal para do projeto """
def main():
    arquivo_csv = "dis-csv-discentes-de-graduacao-de-2025_1.csv"
    arquivo_txt = "saida_discentes.txt"

    alunos = None  # começa vazio

    # loop para simular menu, como se fosse um do-while e switch case
    while True:
        print("\n===== MENU =====")
        print("1 - Carregar dados do CSV")
        print("2 - Mostrar lista de alunos")
        print("3 - Salvar lista em TXT")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            alunos = csv_para_lista(arquivo_csv) # leitura do .csv e carregamento em memória
            print("Dados carregados com sucesso!")

        elif opcao == "2":
            if alunos is not None:
                apresentar_lista(alunos) # impressão no console de todos os alunos
            else:
                print("Você precisa carregar os dados primeiro!")

        elif opcao == "3":
            if alunos is not None:
                salvar_lista_em_txt(alunos, arquivo_txt) # escrita no arquivo de texto
                print("Arquivo salvo com sucesso!")
            else:
                print("Você precisa carregar os dados primeiro!")

        elif opcao == "4":
            nome = input("Digite o nome do aluno:")
            mostrar_um_aluno(alunos, nome) # apresentar apenas UM aluno com base nos dados da planilha

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()