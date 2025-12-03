"""
Sistema de Previsão de Câmbio USD/BRL - LTCalculo3
Usando Equações Diferenciais Estocásticas

VARIÁVEIS EM PORTUGUÊS
Desenvolvido por: Luiz Tiago Wilcke
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'python_modules'))

import numpy as np
import matplotlib.pyplot as plt

from dados import obter_dados_historicos
from modelagem import ModeloGeometricoBrowniano
from visualizacao import plotar_previsao, plotar_distribuicao_final, plotar_risco
from wrapper_c import calcular_risco

def main():
    print("="*60)
    print(" LTCALCULO3 - PREVISÃO DE CÂMBIO USD/BRL")
    print(" Modelo Estocástico com Backend em C")
    print("="*60)
    
    # 1. Carregar Dados Históricos
    print("\n[1] Carregando dados históricos...")
    df = obter_dados_historicos(dias=252) # 1 ano
    preços = df['fechamento'].values
    
    preço_atual = preços[-1]
    print(f"   Cotação atual: R$ {preço_atual:.4f}")
    print(f"   Dados: {len(preços)} dias")
    
    # 2. Calibrar Modelo
    print("\n[2] Calibrando modelo estocástico...")
    modelo = ModeloGeometricoBrowniano(preços)
    parametros = modelo.calibrar()
    
    # 3. Análise de Risco Histórico
    print("\n[3] Calculando métricas de risco...")
    retornos = np.diff(np.log(preços))
    metricas = calcular_risco(retornos, confiança=0.95, taxa_livre_risco=0.0)
    
    print(f"   VaR (95%): {metricas['VaR']*100:.2f}%")
    print(f"   CVaR (95%): {metricas['CVaR']*100:.2f}%")
    print(f"   Sharpe Ratio: {metricas['Sharpe']:.3f}")
    
    # 4. Previsão Monte Carlo
    print("\n[4] Gerando previsões (Monte Carlo)...")
    dias_futuros = 60
    n_simulacoes = 5000
    
    print(f"   Simulações: {n_simulacoes}")
    print(f"   Horizonte: {dias_futuros} dias")
    
    resultado = modelo.prever(dias_futuros=dias_futuros, n_simulacoes=n_simulacoes)
    
    # Estatísticas
    previsao_mediana_30d = resultado['mediana'][29]
    ic_inf_30d = resultado['ic_inferior'][29]
    ic_sup_30d = resultado['ic_superior'][29]
    
    print(f"\n   Previsão 30 dias:")
    print(f"   • Mediana: R$ {previsao_mediana_30d:.4f}")
    print(f"   • IC 95%: [R$ {ic_inf_30d:.4f}, R$ {ic_sup_30d:.4f}]")
    
    # 5. Visualizações
    print("\n[5] Gerando visualizações...")
    
    # Gráfico principal
    fig1 = plotar_previsao(preços[-90:], resultado, dias_futuros)
    fig1.savefig('previsao_cambio.png', dpi=150, bbox_inches='tight')
    print("   ✓ previsao_cambio.png")
    
    # Distribuição final
    fig2 = plotar_distribuicao_final(resultado)
    fig2.savefig('distribuicao_final.png', dpi=150, bbox_inches='tight')
    print("   ✓ distribuicao_final.png")
    
    # Análise de risco
    fig3 = plotar_risco(retornos, metricas)
    fig3.savefig('analise_risco.png', dpi=150, bbox_inches='tight')
    print("   ✓ analise_risco.png")
    
    print("\n" + "="*60)
    print(" ANÁLISE CONCLUÍDA")
    print("="*60)
    print("\nArquivos gerados:")
    print("  • previsao_cambio.png - Trajetória com IC")
    print("  • distribuicao_final.png - Distribuição probabilística")
    print("  • analise_risco.png - Métricas VaR/CVaR/Sharpe")

if __name__ == "__main__":
    main()
