"""
Módulo de Modelagem - Aplicar modelos estocásticos
VARIÁVEIS EM PORTUGUÊS
"""
from wrapper_c import simular_trajetoria, simulacao_monte_carlo, calibrar_modelo
import numpy as np

class ModeloGeometricoBrowniano:
    """Modelo dS/S = μ dt + σ dW"""
    
    def __init__(self, preços_historicos):
        self.preços = preços_historicos
        self.parametros = None
        
    def calibrar(self):
        """Estima μ e σ dos dados."""
        resultado = calibrar_modelo(self.preços)
        self.parametros = resultado
        print(f"Modelo calibrado: μ={resultado['mu']:.4f}, σ={resultado['sigma']:.4f}")
        return self.parametros
        
    def prever(self, dias_futuros=30, n_simulacoes=1000):
        """Gera previsões usando Monte Carlo."""
        if self.parametros is None:
            self.calibrar()
            
        preço_atual = self.preços[-1]
        dt = 1/252  # 252 dias úteis por ano
        
        resultado = simulacao_monte_carlo(
            preço_inicial=preço_atual,
            parametros=self.parametros,
            n_simulacoes=n_simulacoes,
            n_passos=dias_futuros,
            dt=dt
        )
        
        return resultado

class ModeloReversaoMedia:
    """Modelo Ornstein-Uhlenbeck (simplificado)"""
    
    def __init__(self, preços_historicos):
        self.preços = preços_historicos
        self.parametros = None
        
    def calibrar(self):
        """Estima parâmetros de reversão."""
        # Para reversão: ln(S) segue OU
        log_preços = np.log(self.preços)
        
        # Estimar theta e mean_rev por regressão
        diff = np.diff(log_preços)
        media_reverter = np.mean(log_preços)
        theta_est = 0.1 # Taxa típica
        
        sigma_diff = np.std(diff)
        
        self.parametros = {
            'mu': 0.0,
            'sigma': sigma_diff * np.sqrt(252),
            'theta': theta_est,
            'mean_rev': média_reverter
        }
        
        return self.parametros
