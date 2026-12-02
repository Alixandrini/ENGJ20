
import sys
import math
import random
import time

def ler_leitura_mira(rotulo, valor_minimo=0.100, valor_maximo=4.000):
    """
    Realiza a leitura de mira com tratamento de exceções rigoroso.
    Garante que o programa não aborte por erros de digitação (ValueError).
    """
    while True:
        entrada = input(f">> Informe a leitura do fio médio na {rotulo} (m): ").strip().replace(",", ".")
        try:
            leitura = float(entrada)
            if leitura < valor_minimo or leitura > valor_maximo:
                print(f"   [ALERTA DE CAMPO] Leitura fora da mira ({valor_minimo:.3f}m a {valor_maximo:.3f}m). Repita a pontaria.")
                continue
            return leitura
        except ValueError:
            print("   [ERRO DE ENTRADA] Valor numérico inválido. Use formato decimal (ex: 1.452).")

def simular_ruido_ambiental(distancia_visada):
    """
    Gera um erro acidental gaussiano decorrente de refração, vento e pontaria.
    O desvio padrão aumenta proporcionalmente à distância da visada.
    """
    # Desvio padrão proporcional à distância (ordem de grandeza: ~1.5 mm a cada 50 m)
    sigma = (distancia_visada / 50.0) * 0.0015
    ruido = random.gauss(0.0, sigma)
    return ruido

def exibir_cabecalho():
    """Renderiza a apresentação do simulador."""
    print("=" * 72)
    print("    ESCOLA POLITÉCNICA DA UFBA - ENGENHARIA DE AGRIMENSURA E CARTOGRÁFICA    ")
    print("           SIMULADOR TÉCNICO: O DESAFIO DO TOPÓGRAFO (CLI)                 ")
    print("=" * 72)
    print(" MISSÃO:")
    print("  Conduzir um nivelamento geométrico de precisão partindo do RN-01.")
    print("  Transportar a cota pelas estacas intermediárias e fechar no RN-02.")
    print("  O circuito estará sujeito a ruídos acidentais e tolerâncias da NBR 13133.")
    print("-" * 72)

def executar_simulador():
    """Controla o fluxo do jogo de nivelamento."""
    exibir_cabecalho()
    
    operador = input("Identificação do Operador/Equipe: ").strip()
    if not operador:
        operador = "Topógrafo da UFBA"

    cota_rn01 = 100.000  # Cota oficial inicial da Referência de Nível
    cota_oficial_rn02 = 102.450  # Cota de referência do ponto de chegada
    
    estacas = ["EST-01", "EST-02", "EST-03", "EST-04", "RN-02"]
    distancias_trecho_m = [60.0, 50.0, 80.0, 70.0, 40.0]  # Distâncias entre lances
    
    distancia_acumulada_m = 0.0
    cota_calculada = cota_rn01
    plano_instrumento = 0.0
    caderneta = []

    print(f"\n[PARTIDA]: RN-01 | Cota de Referência: {cota_rn01:.3f} m")
    print("Instalando o nível ótico-mecânico na 1ª estação de ré...\n")
    time.sleep(1)

    # Primeira Visada de Ré sobre o RN-01
    leitura_re_rn = ler_leitura_mira("Ré no RN-01")
    ruido_re = simular_ruido_ambiental(50.0)
    leitura_re_real = leitura_re_rn + ruido_re
    plano_instrumento = cota_calculada + leitura_re_real

    caderneta.append({
        "estacao": "RN-01",
        "visada_re": leitura_re_real,
        "visada_vante": 0.0,
        "ai": plano_instrumento,
        "cota": cota_calculada
    })

    print(f" -> Plano de Referência do Aparelho (AI): {plano_instrumento:.4f} m (Ruído residual: {ruido_re * 1000:+.2f} mm)")

    # Laço iterativo através das estacas
    for i, estaca in enumerate(estacas):
        dist_trecho = distancias_trecho_m[i]
        distancia_acumulada_m += dist_trecho
        print("\n" + "-" * 72)
        print(f"LANCE {i + 1} de {len(estacas)}: Visando à vante a estaca [{estaca}] ({dist_trecho:.0f} m de distância)")
        
        # Leitura de Vante
        vante_lida = ler_leitura_mira(f"Vante na estaca {estaca}")
        ruido_vante = simular_ruido_ambiental(dist_trecho)
        vante_real = vante_lida + ruido_vante
        
        # Atualização da Cota
        cota_calculada = plano_instrumento - vante_real
        print(f" -> Cota transferida para {estaca}: {cota_calculada:.4f} m (Ruído do lance: {ruido_vante * 1000:+.2f} mm)")

        # Se não for a última estaca, precisa mudar o nível de posição e fazer nova Ré
        if estaca != "RN-02":
            print(f"Mudando o aparelho de estação para continuar o caminhamento até {estaca}...")
            time.sleep(0.5)
            re_lida = ler_leitura_mira(f"Nova Ré sobre a estaca de mudança {estaca}")
            ruido_re = simular_ruido_ambiental(dist_trecho / 2.0)
            re_real = re_lida + ruido_re
            plano_instrumento = cota_calculada + re_real
            print(f" -> Novo Plano do Aparelho (AI): {plano_instrumento:.4f} m")
            
            caderneta.append({
                "estacao": estaca,
                "visada_re": re_real,
                "visada_vante": vante_real,
                "ai": plano_instrumento,
                "cota": cota_calculada
            })
        else:
            # Ponto de fechamento no RN-02
            caderneta.append({
                "estacao": estaca,
                "visada_re": 0.0,
                "visada_vante": vante_real,
                "ai": plano_instrumento,
                "cota": cota_calculada
            })

    # Verificação de Tolerância Normativa (NBR 13133 - Nivelamento Geométrico Classe IIIN)
    distancia_total_km = distancia_acumulada_m / 1000.0
    coeficiente_tolerancia_mm = 10.0  # 10 mm por sqrt(K)
    tolerancia_admissivel_m = (coeficiente_tolerancia_mm * math.sqrt(distancia_total_km)) / 1000.0
    
    erro_fechamento_m = cota_calculada - cota_oficial_rn02
    erro_fechamento_mm = erro_fechamento_m * 1000.0
    tolerancia_mm = tolerancia_admissivel_m * 1000.0

    aprovado = abs(erro_fechamento_m) <= tolerancia_admissivel_m

    # Exibição do Laudo Final em ASCII
    print("\n" + "=" * 72)
    print("                 LAUDO PERICIAL DE AUDITORIA DE CAMPO                  ")
    print("=" * 72)
    print(f" Operador Responsável        : {operador}")
    print(f" Distância Total Nivelada    : {distancia_acumulada_m:.1f} m ({distancia_total_km:.3f} km)")
    print(f" Cota Oficial de Partida     : {cota_rn01:.3f} m (RN-01)")
    print(f" Cota Oficial de Chegada     : {cota_oficial_rn02:.3f} m (RN-02)")
    print(f" Cota Calculada no Fechamento: {cota_calculada:.4f} m")
    print(f" Erro de Fechamento Linear   : {erro_fechamento_m:+.4f} m ({erro_fechamento_mm:+.2f} mm)")
    print(f" Tolerância Máxima de Norma  : ±{tolerancia_admissivel_m:.4f} m (±{tolerancia_mm:.2f} mm)")
    print("-" * 72)
    
    if aprovado:
        print(" PARECER TÉCNICO: [APROVADO] - Erro compatível com a NBR 13133.")
        print(" O nivelamento atende às exigências para projetos de engenharia civil.")
    else:
        print(" PARECER TÉCNICO: [REPROVADO] - Tolerância extrapolada.")
        print(" ALERTA: Erro acidental/operacional excessivo. O circuito deve ser renivelado.")
    print("=" * 72)

    # Impressão da Caderneta Completa
    print("\nCADERNETA DE CAMPO COMPILADA:")
    print("ESTAÇÃO     VIS_RÉ (m)   VIS_VANTE (m)    PLANO AI (m)    COTA (m)")
    print("-" * 65)
    for reg in caderneta:
        re_str = f"{reg['visada_re']:.3f}" if reg['visada_re'] > 0 else "   ---"
        vt_str = f"{reg['visada_vante']:.3f}" if reg['visada_vante'] > 0 else "   ---"
        print(f"{reg['estacao']:<10} {re_str:>10}  {vt_str:>13}   {reg['ai']:>12.4f}  {reg['cota']:>10.4f}")
    print("-" * 65 + "\n")

if __name__ == "__main__":
    executar_simulador()