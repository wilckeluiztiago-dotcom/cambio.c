#include "ltcalculo3.h"

// Calibração MLE simplificada para modelo geométrico browniano
ResultadoMLE calibrar_mle(double* dados, int n, ParametrosEDE params_iniciais) {
    ResultadoMLE resultado;
    
    // Calcular retornos logarítmicos
    double* retornos = (double*)malloc((n-1) * sizeof(double));
    calcular_retornos_log(retornos, dados, n);
    
    // Para Browniano Geométrico:
    // μ_estimado = média(retornos) + 0.5 * σ²
    // σ_estimado = std(retornos)
    
    double mean_ret = media(retornos, n-1);
    double std_ret = desvio_padrao(retornos, n-1);
    
    resultado.params_estimados.sigma = std_ret;
    resultado.params_estimados.mu = mean_ret + 0.5 * std_ret * std_ret;
    
    // Log-likelihood: L = Σ[-0.5 log(2πσ²) - (rᵢ - μ)²/(2σ²)]
    double log_lik = 0.0;
    for(int i = 0; i < n-1; i++) {
        double residuo = retornos[i] - mean_ret;
        log_lik += -0.5 * log(2.0 * PI * std_ret * std_ret) - (residuo * residuo) / (2.0 * std_ret * std_ret);
    }
    resultado.log_likelihood = log_lik;
    
    free(retornos);
    return resultado;
}

// Filtro de Kalman simplificado (para modelo linear)
void filtro_kalman(double* estados, double* dados, int n, ParametrosEDE params) {
    // Estado: X_t (ex: log(S_t))
    // Observação: Y_t = X_t + ruído de medição
    
    double x = log(dados[0]); // Estado inicial
    double P = 1.0;           // Variância do erro inicial
    
    double Q = params.sigma * params.sigma; // Variância do processo
    double R = 0.001; // Variância da medição (assumida pequena)
    
    estados[0] = exp(x);
    
    for(int i = 1; i < n; i++) {
        // Predição
        double x_pred = x + params.mu; // Modelo simplificado
        double P_pred = P + Q;
        
        // Atualização (observação)
        double y = log(dados[i]);
        double K = P_pred / (P_pred + R); // Ganho de Kalman
        
        x = x_pred + K * (y - x_pred);
        P = (1.0 - K) * P_pred;
        
        estados[i] = exp(x);
    }
}
