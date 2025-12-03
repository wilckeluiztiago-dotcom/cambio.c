#include "ltcalculo3.h"

// Euler-Maruyama: dS = μS dt + σS dW
void euler_maruyama(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido) {
    trajetoria[0] = s0;
    double sqrt_dt = sqrt(dt);
    
    for(int i = 1; i < n_passos; i++) {
        double S = trajetoria[i-1];
        double drift = params.mu * S * dt;
        double difusao = params.sigma * S * sqrt_dt * ruido[i-1];
        trajetoria[i] = S + drift + difusao;
        
        // Evitar valores negativos
        if(trajetoria[i] < 0.0001) trajetoria[i] = 0.0001;
    }
}

// Milstein: Correção de segunda ordem
void milstein(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido) {
    trajetoria[0] = s0;
    double sqrt_dt = sqrt(dt);
    
    for(int i = 1; i < n_passos; i++) {
        double S = trajetoria[i-1];
        double dW = sqrt_dt * ruido[i-1];
        
        double drift = params.mu * S * dt;
        double difusao = params.sigma * S * dW;
        double correcao = 0.5 * params.sigma * params.sigma * S * (dW*dW - dt);
        
        trajetoria[i] = S + drift + difusao + correcao;
        
        if(trajetoria[i] < 0.0001) trajetoria[i] = 0.0001;
    }
}

// Ornstein-Uhlenbeck: dX = θ(μ - X)dt + σ dW
void ornstein_uhlenbeck(double* trajetoria, int n_passos, double dt, double x0, ParametrosEDE params, double* ruido) {
    trajetoria[0] = x0;
    double sqrt_dt = sqrt(dt);
    
    for(int i = 1; i < n_passos; i++) {
        double X = trajetoria[i-1];
        double drift = params.theta * (params.mean_rev - X) * dt;
        double difusao = params.sigma * sqrt_dt * ruido[i-1];
        trajetoria[i] = X + drift + difusao;
    }
}

// Jump-Diffusion (Merton): dS/S = μ dt + σ dW + J dN
void jump_diffusion(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido, int* saltos) {
    // Primeiro, EDE padrão
    euler_maruyama(trajetoria, n_passos, dt, s0, params, ruido);
    
    // Adicionar saltos
    for(int i = 1; i < n_passos; i++) {
        if(saltos[i-1] > 0) {
            // Salto ocorreu
            for(int j = 0; j < saltos[i-1]; j++) {
                double tamanho_salto = params.jump_mean + params.jump_std * box_muller();
                trajetoria[i] *= exp(tamanho_salto);
            }
        }
    }
}
