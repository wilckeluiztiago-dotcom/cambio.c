#ifndef LTCALCULO3_H
#define LTCALCULO3_H

#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// Constantes
#define PI 3.14159265358979323846

// ============= MÓDULO DE EDEs (Equações Diferenciais Estocásticas) =============

typedef struct {
    double mu;        // Drift (tendência)
    double sigma;     // Volatilidade
    double theta;     // Taxa de reversão (Ornstein-Uhlenbeck)
    double mean_rev;  // Nível de reversão
    double lambda;    // Intensidade de saltos
    double jump_mean; // Tamanho médio do salto
    double jump_std;  // Desvio padrão do salto
} ParametrosEDE;

// Solvers
void euler_maruyama(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido);
void milstein(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido);
void ornstein_uhlenbeck(double* trajetoria, int n_passos, double dt, double x0, ParametrosEDE params, double* ruido);
void jump_diffusion(double* trajetoria, int n_passos, double dt, double s0, ParametrosEDE params, double* ruido, int* saltos);

// ============= MÓDULO DE PROCESSOS ESTOCÁSTICOS =============

void gerar_browniano(double* trajetoria, int n_passos, double dt);
void gerar_poisson(int* saltos, int n_passos, double lambda, double dt);
double box_muller(); // Gerador Normal(0,1)

// ============= MÓDULO GARCH =============

typedef struct {
    double omega;     // Constante
    int p;            // Ordem AR
    int q;            // Ordem MA
    double* alpha;    // Coeficientes ARCH (tamanho q)
    double* beta;     // Coeficientes GARCH (tamanho p)
} ParametrosGARCH;

void estimar_garch(double* retornos, int n, ParametrosGARCH* params);
void prever_volatilidade_garch(double* vol_prevista, double* retornos_passados, 
                                ParametrosGARCH params, int n_previsao);

// ============= MÓDULO MONTE CARLO =============

typedef struct {
    double* caminhos;   // Matriz n_simulacoes x n_passos
    int n_simulacoes;
    int n_passos;
    double dt;
} SimulacaoMonteCarlo;

SimulacaoMonteCarlo* criar_monte_carlo(int n_simulacoes, int n_passos, double dt);
void simular_monte_carlo(SimulacaoMonteCarlo* sim, double s0, ParametrosEDE params);
void calcular_intervalos_confianca(SimulacaoMonteCarlo* sim, double* mediana, 
                                   double* ic_inf, double* ic_sup, int n_passos);
void liberar_monte_carlo(SimulacaoMonteCarlo* sim);

// ============= MÓDULO DE CALIBRAÇÃO =============

typedef struct {
    double log_likelihood;
    ParametrosEDE params_estimados;
} ResultadoMLE;

ResultadoMLE calibrar_mle(double* dados, int n, ParametrosEDE params_iniciais);
void filtro_kalman(double* estados, double* dados, int n, ParametrosEDE params);

// ============= MÓDULO DE ANÁLISE DE RISCO =============

double calcular_var(double* retornos, int n, double confianca);
double calcular_cvar(double* retornos, int n, double confianca);
double calcular_sharpe(double* retornos, int n, double taxa_livre_risco);
double calcular_volatilidade(double* retornos, int n);

// Utilidades
double media(double* dados, int n);
double desvio_padrao(double* dados, int n);
void calcular_retornos_log(double* retornos, double* precos, int n);

#endif
