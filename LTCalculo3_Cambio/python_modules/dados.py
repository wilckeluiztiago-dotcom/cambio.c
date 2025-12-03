"""
Módulo de Dados - Coleta histórico USD/BRL
VARIÁVEIS EM PORTUGUÊS
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def obter_dados_historicos(dias=365):
    """
    Simula dados históricos USD/BRL.
    Em produção: usar API do Banco Central ou yfinance.
    """
    # Dados simulados baseados em valores realistas (2024)
    np.random.seed(42)
    
    datas = pd.date_range(end=datetime.now(), periods=dias, freq='D')
    
    # Preço inicial aprox USD/BRL
    preço_inicial = 5.0
    
    # Simular usando GBM
    mu = 0.0001 # Drift pequeno
    sigma = 0.015 # Volatilidade diária ~1.5%
    
    retornos = np.random.normal(mu, sigma, dias)
    preços = preço_inicial * np.exp(np.cumsum(retornos))
    
    df = pd.DataFrame({
        'data': datas,
        'fechamento': preços
    })
    
    return df

def obter_dados_api_bacen(codigo='1', data_inicio=None, data_fim=None):
    """
    Placeholder para API do Banco Central.
    Código 1 = USD/BRL (PTAX)
    
    Requer: pip install python-bcb
    """
    try:
        from bcb import sgs
        
        if data_inicio is None:
            data_inicio = (datetime.now() - timedelta(days=365)).strftime('%d/%m/%Y')
        if data_fim is None:
            data_fim = datetime.now().strftime('%d/%m/%Y')
        
        dados = sgs.get({'USD': 1}, start=data_inicio, end=data_fim)
        return dados.reset_index().rename(columns={'index': 'data', 'USD': 'fechamento'})
    except:
        print("API BACEN indisponível. Usando dados simulados.")
        return obter_dados_historicos()
