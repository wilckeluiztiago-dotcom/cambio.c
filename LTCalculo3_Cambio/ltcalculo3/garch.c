#include "ltcalculo3.h"

// Estimação GARCH(1,1) simplificada
void estimar_garch(double* retornos, int n, ParametrosGARCH* params) {
    // GARCH(1,1): σ²ₜ = ω + α ε²ₜ₋₁ + β σ²ₜ₋₁
    // Estimação simplificada usando MLE aproximado
    
    params->p = 1;
    params->q = 1;
    params->alpha = (double*)malloc(sizeof(double));
    params->beta = (double*)malloc(sizeof(double));
    
    // Valores iniciais típicos
    params->omega = 0.00001;
    params->alpha[0] = 0.1;
    params->beta[0] = 0.85;
    
    // Variância incondicional
    double var_incond = calcular_volatilidade(retornos, n);
    var_incond = var_incond * var_incond;
    
    // Ajuste simples: ω = σ² (1 - α - β)
    params->omega = var_incond * (1.0 - params->alpha[0] - params->beta[0]);
    if(params->omega < 0) params->omega = 0.00001;
}

void prever_volatilidade_garch(double* vol_prevista, double* retornos_passados, 
                                ParametrosGARCH params, int n_previsao) {
    // Volatilidade atual (última observação)
    int n_obs = 100; // Assumindo que temos 100 observações passadas
    double sigma2 = calcular_volatilidade(retornos_passados, n_obs);
    sigma2 = sigma2 * sigma2;
    
    double epsilon2 = retornos_passados[n_obs-1] * retornos_passados[n_obs-1];
    
    for(int i = 0; i < n_previsao; i++) {
        // σ²ₜ₊₁ = ω + α ε²ₜ + β σ²ₜ
        sigma2 = params.omega + params.alpha[0] * epsilon2 + params.beta[0] * sigma2;
        vol_prevista[i] = sqrt(sigma2);
        
        // Para h-passos à frente, usar previsão de σ²
        epsilon2 = sigma2; // E[ε²ₜ₊₁] = σ²ₜ₊₁
    }
}
