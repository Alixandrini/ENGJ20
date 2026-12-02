# %% [markdown]
# ---
# title: Quiz Cartográfico
# author: Mauro Alixandrini
# date: 05/10/2026
# ---

# %%
#| echo: false
"""
===============================================================================
COMPONENTE CURRICULAR: ENGJ20 - Programação Aplicada
Escola Politécnica - Universidade Federal da Bahia (UFBA)
AULA 09: Jogos Cartográficos e Scripts CLI
PROJETO: Quiz Dinâmico de Projeções e Datum
===============================================================================
Instruções de Execução via Terminal:
    python quiz_cartografico.py
    ou passando o nome como argumento CLI:
    python quiz_cartografico.py --jogador "Mauro Alixandrini"
===============================================================================
"""

import sys
import random
import time

# Banco de dados de cenários cartográficos reais e parâmetros geodésicos
BANCO_DE_QUESTOES = [
    {
        "cenario": "Mapeamento cadastral urbano do município de Salvador - BA com fins tributários e de demarcação de lotes.",
        "pergunta_datum": "Qual é o Datum geodésico oficial vigente para o levantamento?",
        "resposta_datum": "SIRGAS2000",
        "pergunta_propriedade": "Qual é a propriedade deformacional exigida para manter ângulos e formas de feições pequenas sem distorção angular?",
        "resposta_propriedade": "CONFORME",
        "pergunta_epsg": "Qual o código EPSG da projeção UTM aplicável para Salvador (Fuso 24 Sul) neste Datum?",
        "resposta_epsg": "31984",
        "dica_epsg": "Fuso 24S em SIRGAS 2000 (Dica: começa com 319..)"
    },
    {
        "cenario": "Cálculo e fiscalização de área total de preservação de vegetação nativa em uma microbacia hidrográfica no semiárido baiano.",
        "pergunta_datum": "Qual o sistema geodésico de referência oficial do Brasil desde 2015?",
        "resposta_datum": "SIRGAS2000",
        "pergunta_propriedade": "Para comparação e cálculo rigoroso de superfícies e áreas territoriais, qual tipo de projeção deve ser priorizado?",
        "resposta_propriedade": "EQUIVALENTE",
        "pergunta_epsg": "Em projetos globais/nacionais do IBGE sem projeção (coordenadas geográficas SIRGAS 2000), qual é o código EPSG?",
        "resposta_epsg": "4674",
        "dica_epsg": "Coordenadas geográficas SIRGAS 2000 (Latitude/Longitude)"
    },
    {
        "cenario": "Digitalização e compatibilização de uma planta topográfica histórica do Recôncavo Baiano levantada originalmente em 1982.",
        "pergunta_datum": "Qual era o Datum planimétrico geocêntrico/topocêntrico oficial do Brasil instituído no final da década de 1970?",
        "resposta_datum": "SAD69",
        "pergunta_propriedade": "O sistema UTM adotado na sistemática da época preserva qual propriedade geométrica?",
        "resposta_propriedade": "CONFORME",
        "pergunta_epsg": "Qual o código EPSG para a Projeção UTM Fuso 24 Sul utilizando o datum SAD 69?",
        "resposta_epsg": "29184",
        "dica_epsg": "Fuso 24S no datum histórico SAD 69 (Dica: começa com 291..)"
    },
    {
        "cenario": "Planejamento de rotas e análise de distâncias ao longo de linhas de transmissão partindo de Paulo Afonso - BA.",
        "pergunta_datum": "Qual o Datum geodésico a ser adotado no projeto para conformidade com a legislação brasileira?",
        "resposta_datum": "SIRGAS2000",
        "pergunta_propriedade": "Qual é a classificação da projeção que preserva a escala correta e distâncias sem distorção ao longo de certas direções?",
        "resposta_propriedade": "EQUIDISTANTE",
        "pergunta_epsg": "Em qual fuso UTM se localiza a maior parte da faixa territorial do estado da Bahia?",
        "resposta_epsg": "24",
        "dica_epsg": "Informe apenas o número do fuso (entre 18 e 25)"
    }
]

def obter_nome_jogador():
    """Captura o nome do operador por argumentos sys.argv ou por input interativo."""
    if len(sys.argv) > 1:
        for idx, arg in enumerate(sys.argv):
            if arg in ("--jogador", "-j") and idx + 1 < len(sys.argv):
                return sys.argv[idx + 1]
    
    print("=" * 70)
    print(" SISTEMA DE TREINAMENTO CARTOGRÁFICO - CLI INTERATIVO (ENGJ20) ")
    print("=" * 70)
    nome = input("Informe a identificação do operador/estudante: ").strip()
    return nome if nome else "Operador Padrão"

def exibir_banner(jogador):
    """Exibe o cabeçalho inicial do jogo."""
    print("\n" + "#" * 70)
    print(f" OPERADOR ATIVO: {jogador.upper()}")
    print(" MISSÃO: Resolver desafios geodésicos reais e validar projeções.")
    print(" REGRAS:")
    print("   - Acerto de Datum: +10 pontos")
    print("   - Acerto de Propriedade Deformacional: +15 pontos")
    print("   - Acerto de Código EPSG: +25 pontos")
    print("   - Resposta incorreta: Penalidade proporcional (-5 pontos)")
    print("#" * 70 + "\n")
    time.sleep(1)

def validar_resposta(prompt, resposta_correta, dica=None):
    """
    Controla o laço interno de tentativas com validação de entrada,
    uso de break/continue e pontuação penalizada.
    """
    tentativas = 0
    while True:
        entrada = input(f"{prompt}\n>> ").strip().upper()
        
        # Controle de fluxo com continue para entradas em branco
        if not entrada:
            print("Entrada vazia detectada. Por favor, digite uma resposta.\n")
            continue

        tentativas += 1

        if entrada == resposta_correta.upper():
            print(f" -> CORRETO! Resposta confirmada em {tentativas} tentativa(s).\n")
            if tentativas == 1:
                return True, 0
            else:
                return True, (tentativas - 1) * 3  # Penalidade por tentativas extras
        else:
            print(" -> INCORRETO!")
            if dica and tentativas == 1:
                print(f"    [DICA DO SISTEMA]: {dica}")
            
            opcao = input("    Deseja tentar novamente esta etapa? (S/N): ").strip().upper()
            if opcao != "S":
                print(f"    Gabarito da etapa: {resposta_correta}\n")
                return False, 5  # Penalidade por desistência/erro definitivo

def exibir_ranking(nome_jogador, pontuacao_total, acertos_totais, total_etapas):
    """Renderiza a tabela de desempenho final formatada em ASCII."""
    aproveitamento = (acertos_totais / total_etapas) * 100 if total_etapas > 0 else 0
    status = "APROVADO NA INSPEÇÃO TÉCNICA" if aproveitamento >= 70 else "REQUER REVISÃO TEÓRICA"

    print("+" + "-" * 68 + "+")
    print("|" + " RESUMO DE INSPEÇÃO CARTOGRÁFICA - ENGJ20 ".center(68) + "|")
    print("+" + "-" * 68 + "+")
    print(f"| Operador Analisado     : {nome_jogador:<43} |")
    print(f"| Pontuação Final Obtida : {pontuacao_total:>5} pontos{'':<36} |")
    print(f"| Etapas Validadas       : {acertos_totais:>2} de {total_etapas:<2}{'':<40} |")
    print(f"| Aproveitamento Global  : {aproveitamento:>6.1f}%{'':<41} |")
    print(f"| Parecer da Auditoria   : {status:<43} |")
    print("+" + "-" * 68 + "+")
    print("| LEGENDA DE PADRONIZAÇÃO:                                           |")
    print("| - SIRGAS2000: Sistema de Referência Geocêntrico para as Américas.  |")
    print("| - SAD69: South American Datum 1969 (histórico/conversões).         |")
    print("| - Projeção UTM: Cilíndrica Transversa Conforme de Gauss-Krüger.    |")
    print("+" + "-" * 68 + "+\n")

def main():
    """Função principal com o laço do jogo."""
    jogador = obter_nome_jogador()
    exibir_banner(jogador)

    perguntas = BANCO_DE_QUESTOES.copy()
    random.shuffle(perguntas)

    pontuacao = 0
    total_acertos = 0
    etapas_totais = 0
    rodada = 1

    # Laço principal do jogo (while True)
    while True:
        if not perguntas:
            print("\nTodos os cenários do banco de dados foram avaliados!")
            break

        cenario_atual = perguntas.pop(0)

        print(f"\n[RODADA {rodada}] CENÁRIO GEODÉSICO:")
        print(f"\"{cenario_atual['cenario']}\"")
        print("-" * 70)

        # Etapa 1: Datum
        etapas_totais += 1
        ok_datum, penalidade = validar_resposta(
            cenario_atual["pergunta_datum"],
            cenario_atual["resposta_datum"]
        )
        if ok_datum:
            pontuacao += max(0, 10 - penalidade)
            total_acertos += 1
        else:
            pontuacao = max(0, pontuacao - penalidade)

        # Etapa 2: Propriedade Deformacional
        etapas_totais += 1
        ok_prop, penalidade = validar_resposta(
            cenario_atual["pergunta_propriedade"] + "\n(Opções: CONFORME, EQUIVALENTE, EQUIDISTANTE, AFILATICA)",
            cenario_atual["resposta_propriedade"]
        )
        if ok_prop:
            pontuacao += max(0, 15 - penalidade)
            total_acertos += 1
        else:
            pontuacao = max(0, pontuacao - penalidade)

        # Etapa 3: Código EPSG
        etapas_totais += 1
        ok_epsg, penalidade = validar_resposta(
            cenario_atual["pergunta_epsg"],
            cenario_atual["resposta_epsg"],
            dica=cenario_atual.get("dica_epsg")
        )
        if ok_epsg:
            pontuacao += max(0, 25 - penalidade)
            total_acertos += 1
        else:
            pontuacao = max(0, pontuacao - penalidade)

        print(f">> Pontuação parcial de {jogador}: {pontuacao} pontos")

        # Pergunta de continuidade do laço principal
        continuar = input("\nDeseja analisar o próximo cenário geodésico? (S/N): ").strip().upper()
        if continuar != "S":
            print("\nEncerrando a sessão de treinamento por solicitação do usuário...")
            break  # Interrupção voluntária do jogo via break

        rodada += 1

    # Relatório final formatado
    exibir_ranking(jogador, pontuacao, total_acertos, etapas_totais)

if __name__ == "__main__":
    main()