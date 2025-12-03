#include "ltcalculo3.h"

SimulacaoMonteCarlo* criar_monte_carlo(int n_simulacoes, int n_passos, double dt) {
    SimulacaoMonteCarlo* sim = (SimulacaoMonteCarlo*)malloc(sizeof(SimulacaoMonteCarlo));
    sim->n_simulacoes = n_simulacoes;
    sim->n_passos = n_passos;
    sim->dt = dt;
    sim->caminhos = (double*)calloc(n_simulacoes * n_passos, sizeof(double));
    return sim;
}

void liberar_monte_carlo(SimulacaoMonteCarlo* sim) {
    free(sim->caminhos);
    free(sim);
}

void simular_monte_carlo(SimulacaoMonteCarlo* sim, double s0, ParametrosEDE params) {
    srand(time(NULL));
    
    for(int i = 0; i < sim->n_simulacoes; i++) {
        // Gerar ruído para esta simulação
        double* ruido = (double*)malloc(sim->n_passos * sizeof(double));
        for(int j = 0; j < sim->n_passos; j++) {
            ruido[j] = box_muller();
        }
        
        // Simular trajetória
        double* traj = &sim->caminhos[i * sim->n_passos];
        euler_maruyama(traj, sim->n_passos, sim->dt, s0, params, ruido);
        
        free(ruido);
    }
}

void calcular_intervalos_confianca(SimulacaoMonteCarlo* sim, double* mediana, 
                                   double* ic_inf, double* ic_sup, int n_passos) {
    // Para cada passo de tempo, calcular quantis
    for(int t = 0; t < n_passos; t++) {
        // Coletar todos os valores neste tempo
        double* valores = (double*)malloc(sim->n_simulacoes * sizeof(double));
        for(int i = 0; i < sim->n_simulacoes; i++) {
            valores[i] = sim->caminhos[i * sim->n_passos + t];
        }
        
        // Ordenar
        for(int i = 0; i < sim->n_simulacoes - 1; i++) {
            for(int j = i + 1; j < sim->n_simulacoes; j++) {
                if(valores[i] > valores[j]) {
                    double temp = valores[i];
                    valores[i] = valores[j];
                    valores[j] = temp;
                }
            }
        }
        
        // Quantis (95%: 2.5% e 97.5%)
        int idx_inf = (int)(0.025 * sim->n_simulacoes);
        int idx_med = sim->n_simulacoes / 2;
        int idx_sup = (int)(0.975 * sim->n_simulacoes);
        
        ic_inf[t] = valores[idx_inf];
        mediana[t] = valores[idx_med];
        ic_sup[t] = valores[idx_sup];
        
        free(valores);
    }
}
