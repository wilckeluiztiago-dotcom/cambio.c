"""
Wrapper Python para biblioteca ltcalculo3.so
Interface com ctypes - VARIÁVEIS EM PORTUGUÊS
"""
import ctypes
import os
import numpy as np

# Carregar biblioteca
_caminho_lib = os.path.join(os.path.dirname(__file__), '..', 'ltcalculo3', 'libltcalculo3.so')
_lib = ctypes.CDLL(_caminho_lib)

# ============= ESTRUTURAS =============

class ParametrosEDE(ctypes.Structure):
    _fields_ = [
        ("mu", ctypes.c_double),
        ("sigma", ctypes.c_double),
        ("theta", ctypes.c_double),
        ("mean_rev", ctypes.c_double),
        ("lambda_", ctypes.c_double),  # Evitar conflito com palavra-chave
        ("jump_mean", ctypes.c_double),
        ("jump_std", ctypes.c_double)
    ]

class ParametrosGARCH(ctypes.Structure):
    _fields_ = [
        ("omega", ctypes.c_double),
        ("p", ctypes.c_int),
        ("q", ctypes.c_int),
        ("alpha", ctypes.POINTER(ctypes.c_double)),
        ("beta", ctypes.POINTER(ctypes.c_double))
    ]

class SimulacaoMonteCarlo(ctypes.Structure):
    _fields_ = [
        ("caminhos", ctypes.POINTER(ctypes.c_double)),
        ("n_simulacoes", ctypes.c_int),
        ("n_passos", ctypes.c_int),
        ("dt", ctypes.c_double)
    ]

class ResultadoMLE(ctypes.Structure):
    _fields_ = [
        ("log_likelihood", ctypes.c_double),
        ("params_estimados", ParametrosEDE)
    ]

# ============= PROTÓTIPOS =============

# EDEs
_lib.euler_maruyama.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double, 
                                 ctypes.c_double, ParametrosEDE, ctypes.POINTER(ctypes.c_double)]
_lib.milstein.argtypes = _lib.euler_maruyama.argtypes
_lib.ornstein_uhlenbeck.argtypes = _lib.euler_maruyama.argtypes

# Processos
_lib.box_muller.restype = ctypes.c_double
_lib.gerar_browniano.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double]

# Monte Carlo
_lib.criar_monte_carlo.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_double]
_lib.criar_monte_carlo.restype = ctypes.POINTER(SimulacaoMonteCarlo)
_lib.simular_monte_carlo.argtypes = [ctypes.POINTER(SimulacaoMonteCarlo), ctypes.c_double, ParametrosEDE]
_lib.calcular_intervalos_confianca.argtypes = [ctypes.POINTER(SimulacaoMonteCarlo), 
                                                 ctypes.POINTER(ctypes.c_double),
                                                 ctypes.POINTER(ctypes.c_double),
                                                 ctypes.POINTER(ctypes.c_double),
                                                 ctypes.c_int]
_lib.liberar_monte_carlo.argtypes = [ctypes.POINTER(SimulacaoMonteCarlo)]

# Análise
_lib.calcular_var.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double]
_lib.calcular_var.restype = ctypes.c_double
_lib.calcular_cvar.argtypes = _lib.calcular_var.argtypes
_lib.calcular_cvar.restype = ctypes.c_double
_lib.calcular_sharpe.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_double]
_lib.calcular_sharpe.restype = ctypes.c_double

# Utilidades
_lib.calcular_retornos_log.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.c_int]
_lib.calcular_volatilidade.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int]
_lib.calcular_volatilidade.restype = ctypes.c_double

# Calibração
_lib.calibrar_mle.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ParametrosEDE]
_lib.calibrar_mle.restype = ResultadoMLE

# ============= FUNÇÕES PYTHON (VARIÁVEIS EM PORTUGUÊS) =============

def simular_trajetoria(preço_inicial, parametros, n_passos, dt, metodo='euler'):
    """Simula uma trajetória de preço usando EDE."""
    trajetoria = np.zeros(n_passos, dtype=np.float64)
    ruido = np.random.normal(0, 1, n_passos).astype(np.float64)
    
    params_c = ParametrosEDE(
        mu=parametros.get('mu', 0.05),
        sigma=parametros.get('sigma', 0.15),
        theta=parametros.get('theta', 0.0),
        mean_rev=parametros.get('mean_rev', 0.0),
        lambda_=parametros.get('lambda', 0.0),
        jump_mean=parametros.get('jump_mean', 0.0),
        jump_std=parametros.get('jump_std', 0.0)
    )
    
    if metodo == 'euler':
        _lib.euler_maruyama(trajetoria.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                            n_passos, dt, preço_inicial, params_c,
                            ruido.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
    elif metodo == 'milstein':
        _lib.milstein(trajetoria.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                      n_passos, dt, preço_inicial, params_c,
                      ruido.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
    
    return trajetoria

def simulacao_monte_carlo(preço_inicial, parametros, n_simulacoes, n_passos, dt):
    """Executa simulação de Monte Carlo."""
    params_c = ParametrosEDE(
        mu=parametros.get('mu', 0.05),
        sigma=parametros.get('sigma', 0.15),
        theta=0.0, mean_rev=0.0, lambda_=0.0, jump_mean=0.0, jump_std=0.0
    )
    
    sim = _lib.criar_monte_carlo(n_simulacoes, n_passos, dt)
    _lib.simular_monte_carlo(sim, preço_inicial, params_c)
    
    # Converter caminhos para numpy
    caminhos = np.ctypeslib.as_array(sim.contents.caminhos, shape=(n_simulacoes, n_passos))
    
    # Calcular intervalos
    mediana = np.zeros(n_passos, dtype=np.float64)
    ic_inf = np.zeros(n_passos, dtype=np.float64)
    ic_sup = np.zeros(n_passos, dtype=np.float64)
    
    _lib.calcular_intervalos_confianca(sim,
                                        mediana.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                        ic_inf.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                        ic_sup.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                        n_passos)
    
    resultado = {
        'caminhos': np.copy(caminhos),
        'mediana': mediana,
        'ic_inferior': ic_inf,
        'ic_superior': ic_sup
    }
    
    _lib.liberar_monte_carlo(sim)
    return resultado

def calibrar_modelo(preços):
    """Calibra modelo usando MLE."""
    dados = preços.astype(np.float64)
    params_iniciais = ParametrosEDE(mu=0.0, sigma=0.1, theta=0.0, mean_rev=0.0,
                                     lambda_=0.0, jump_mean=0.0, jump_std=0.0)
    
    resultado = _lib.calibrar_mle(dados.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                   len(dados), params_iniciais)
    
    return {
        'mu': resultado.params_estimados.mu,
        'sigma': resultado.params_estimados.sigma,
        'log_likelihood': resultado.log_likelihood
    }

def calcular_risco(retornos, confiança=0.95, taxa_livre_risco=0.0):
    """Calcula métricas de risco."""
    ret_array = retornos.astype(np.float64)
    
    var = _lib.calcular_var(ret_array.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                            len(ret_array), confiança)
    cvar = _lib.calcular_cvar(ret_array.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                              len(ret_array), confiança)
    sharpe = _lib.calcular_sharpe(ret_array.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                                   len(ret_array), taxa_livre_risco)
    
    return {'VaR': var, 'CVaR': cvar, 'Sharpe': sharpe}
