#include "ltcalculo3.h"

// Box-Muller: Gera Normal(0,1)
double box_muller() {
    static int tem_spare = 0;
    static double spare;
    
    if(tem_spare) {
        tem_spare = 0;
        return spare;
    }
    
    tem_spare = 1;
    double u = ((double)rand() / RAND_MAX);
    double v = ((double)rand() / RAND_MAX);
    
    if(u < 1e-10) u = 1e-10; // Evitar log(0)
    
    double r = sqrt(-2.0 * log(u));
    double theta = 2.0 * PI * v;
    
    spare = r * sin(theta);
    return r * cos(theta);
}

// Gerar Movimento Browniano
void gerar_browniano(double* trajetoria, int n_passos, double dt) {
    trajetoria[0] = 0.0;
    double sqrt_dt = sqrt(dt);
    
    for(int i = 1; i < n_passos; i++) {
        trajetoria[i] = trajetoria[i-1] + sqrt_dt * box_muller();
    }
}

// Gerar Processo de Poisson
void gerar_poisson(int* saltos, int n_passos, double lambda, double dt) {
    double prob_salto = lambda * dt;
    
    for(int i = 0; i < n_passos; i++) {
        saltos[i] = 0;
        double u = ((double)rand() / RAND_MAX);
        
        // Poisson simplificado: P(N=1) ≈ λΔt para pequeno Δt
        if(u < prob_salto) {
            saltos[i] = 1;
        }
    }
}
