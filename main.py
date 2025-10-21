# ====================================================================
# CONFIGURAÇÕES GLOBAIS (CONSTANTES)
# Definindo os códigos ANSI para cores.
# Essas constantes facilitam a leitura do código.
VERDE_NEON = '\033[92m'
VERMELHO_NEON = '\033[91m'
RESET = '\033[0m'  # Código para resetar a cor para o padrão do terminal


# ====================================================================

def cadastrar_notas():
    """
    Permite ao usuário inserir notas e as armazena em uma lista.
    Usa um loop 'while' e tratamento de erro 'try/except'.
    """
    notas = []
    while True:
        # Pede a entrada do usuário
        entrada = input("Digite a nota (ou 'fim' para terminar): ")

        # 1. Condicional para sair do loop
        if entrada.lower() == 'fim':
            break

            # 2. Tratamento de erro para garantir que é um número
        try:
            nota = float(entrada)

            # 3. Condicional para validar se a nota está entre 0 e 10
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print(f"{VERMELHO_NEON}Nota inválida.{RESET} Digite um valor entre 0 e 10.")

        except ValueError:
            print(f"{VERMELHO_NEON}Entrada inválida.{RESET} Digite um número válido ou 'fim'.")

    return notas


def calcular_media(lista_notas):
    """
    Calcula a média aritmética das notas.
    """
    # Condicional para evitar ZeroDivisionError se a lista estiver vazia
    if not lista_notas:
        return 0

    soma = sum(lista_notas)
    quantidade = len(lista_notas)

    media = soma / quantidade

    return media


def determinar_situacao(media):
    """
    Determina a situação do aluno (Aprovado ou Reprovado) baseado na média.
    """
    # Estrutura Condicional principal (IF/ELSE)
    if media >= 7:
        situacao = "APROVADO"
    else:
        situacao = "REPROVADO"

    return situacao


def exibir_relatorio(notas, media, situacao):
    """
    Exibe o relatório final com cores e formatação.
    """
    # Espaçamento para o relatório final
    print("\n")

    print("--- RELATÓRIO FINAL DO ALUNO ---")
    print(f"Notas Lançadas: {notas}")

    # Formatando a média com 2 casas decimais
    print(f"Média Calculada: {media:.2f}")

    # Lógica condicional para definir a cor da mensagem
    if situacao == "APROVADO":
        cor = VERDE_NEON
        mensagem = "Parabéns!"
    else:  # REPROVADO
        cor = VERMELHO_NEON
        mensagem = "Estude um pouco mais!"

    # Imprime a situação com cor (sem repetição!)
    print(f"Situação Final: {cor}{situacao}{RESET} - {mensagem}")

    print("---- FIM DO RELATÓRIO ----")
    # Espaçamento final
    print("\n")


def rodar_sistema():
    """
    Função principal que coordena a execução do sistema.
    """
    print("--- SISTEMA GESTÃO DE NOTAS ---")

    # Espaçamento inicial solicitado
    print("\n")

    # 1. Chamar a função de cadastro
    minhas_notas = cadastrar_notas()

    # 2. Chamar a função de cálculo
    media_final = calcular_media(minhas_notas)

    # 3. Chamar a função de situação
    situacao_final = determinar_situacao(media_final)

    # 4. Chamar a função de relatório
    exibir_relatorio(minhas_notas, media_final, situacao_final)


# ====================================================================
# INÍCIO DO PROGRAMA
# Esta linha chama a função principal para iniciar o sistema
if __name__ == "__main__":
    rodar_sistema()
# ====================================================================