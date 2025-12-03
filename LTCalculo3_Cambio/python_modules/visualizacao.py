"""
Módulo de Visualização - Gráficos e Dashboard
VARIÁVEIS EM PORTUGUÊS
"""
import matplotlib.pyplot as plt
import numpy as np

def plotar_previsao(dados_historicos, resultado_monte_carlo, dias_futuros):
    """Plota histórico + previsão com intervalos de confiança."""
    plt.figure(figsize=(14, 7))
    plt.style.use('dark_background')
    
    # Histórico
    n_hist = len(dados_historicos)
    plt.plot(range(-n_hist, 0), dados_historicos, 'cyan', linewidth=2, label='Histórico USD/BRL')
    
    # Previsão
    tempo_futuro = range(0, dias_futuros)
    plt.plot(tempo_futuro, resultado_monte_carlo['mediana'], 'lime', linewidth=3, label='Mediana (Previsão)')
    plt.fill_between(tempo_futuro, 
                      resultado_monte_carlo['ic_inferior'],
                      resultado_monte_carlo['ic_superior'],
                      color='yellow', alpha=0.3, label='IC 95%')
    
    # Cenários individuais (sample)
    for i in range(min(50, resultado_monte_carlo['caminhos'].shape[0])):
        plt.plot(tempo_futuro, resultado_monte_carlo['caminhos'][i, :], 
                 'white', alpha=0.05, linewidth=0.5)
    
    plt.axvline(0, color='red', linestyle='--', label='Hoje')
    plt.xlabel('Dias')
    plt.ylabel('Taxa de Câmbio (BRL/USD)')
    plt.title('Previsão USD/BRL - Modelo Estocástico (LTCalculo3)')
    plt.legend()
    plt.grid(True, alpha=0.2)
    
    return plt.gcf()

def plotar_distribuicao_final(resultado_monte_carlo):
    """Histograma da distribuição final de preços."""
    plt.figure(figsize=(10, 6))
    plt.style.use('dark_background')
    
    preços_finais = resultado_monte_carlo['caminhos'][:, -1]
    
    plt.hist(preços_finais, bins=50, density=True, color='cyan', alpha=0.7, edgecolor='white')
    
    # Estatísticas
    mediana = np.median(preços_finais)
    q05 = np.percentile(preços_finais, 5)
    q95 = np.percentile(preços_finais, 95)
    
    plt.axvline(mediana, color='lime', linestyle='--', linewidth=2, label=f'Mediana: {mediana:.2f}')
    plt.axvline(q05, color='yellow', linestyle=':', linewidth=2, label=f'5º Percentil: {q05:.2f}')
    plt.axvline(q95, color='yellow', linestyle=':', linewidth=2, label=f'95º Percentil: {q95:.2f}')
    
    plt.xlabel('Taxa de Câmbio (BRL/USD)')
    plt.ylabel('Densidade de Probabilidade')
    plt.title('Distribuição de Preços Futuros')
    plt.legend()
    plt.grid(True, alpha=0.2)
    
    return plt.gcf()

def plotar_risco(retornos, metricas_risco):
    """Visualiza métricas de risco."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.patch.set_facecolor('#0a0a0a')
    
    # Distribuição de retornos
    ax1.hist(retornos, bins=50, density=True, color='cyan', alpha=0.7)
    ax1.axvline(-metricas_risco['VaR'], color='red', linestyle='--', linewidth=2, label=f"VaR 95%: {metricas_risco['VaR']*100:.2f}%")
    ax1.axvline(-metricas_risco['CVaR'], color='orange', linestyle='--', linewidth=2, label=f"CVaR 95%: {metricas_risco['CVaR']*100:.2f}%")
    ax1.set_xlabel('Retorno Diário')
    ax1.set_ylabel('Densidade')
    ax1.set_title('Distribuição de Retornos')
    ax1.legend()
    ax1.grid(True, alpha=0.2)
    ax1.set_facecolor('#0a0a0a')
    
    # Métricas
    metricas_nomes = ['Sharpe', 'VaR (%)', 'CVaR (%)']
    metricas_valores = [metricas_risco['Sharpe'], metricas_risco['VaR']*100, metricas_risco['CVaR']*100]
    cores = ['lime', 'red', 'orange']
    
    barras = ax2.bar(metricas_nomes, metricas_valores, color=cores, alpha=0.7)
    ax2.set_ylabel('Valor')
    ax2.set_title('Métricas de Risco Ajustado')
    ax2.grid(True, alpha=0.2, axis='y')
    ax2.set_facecolor('#0a0a0a')
    
    for barra in barras:
        altura = barra.get_height()
        ax2.text(barra.get_x() + barra.get_width()/2., altura,
                 f'{altura:.3f}', ha='center', va='bottom', color='white')
    
    plt.tight_layout()
    return fig
