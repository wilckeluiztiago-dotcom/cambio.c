#include "ltcalculo3.h"

// Utilidades
double media(double* dados, int n) {
    double soma = 0.0;
    for(int i = 0; i < n; i++) soma += dados[i];
    return soma / n;
}

double desvio_padrao(double* dados, int n) {
    double m = media(dados, n);
    double soma_sq = 0.0;
    for(int i = 0; i < n; i++) {
        double diff = dados[i] - m;
        soma_sq += diff * diff;
    }
    return sqrt(soma_sq / (n - 1));
}

void calcular_retornos_log(double* retornos, double* precos, int n) {
    for(int i = 0; i < n-1; i++) {
        retornos[i] = log(precos[i+1] / precos[i]);
    }
}

double calcular_volatilidade(double* retornos, int n) {
    return desvio_padrao(retornos, n);
}

// VaR (Value at Risk)
double calcular_var(double* retornos, int n, double confianca) {
    // Ordenar retornos
    double* sorted = (double*)malloc(n * sizeof(double));
    memcpy(sorted, retornos, n * sizeof(double));
    
    for(int i = 0; i < n-1; i++) {
        for(int j = i+1; j < n; j++) {
            if(sorted[i] > sorted[j]) {
                double temp = sorted[i];
                sorted[i] = sorted[j];
                sorted[j] = temp;
            }
        }
    }
    
    // Quantil (1 - confiança)
    int idx = (int)((1.0 - confianca) * n);
    double var = -sorted[idx]; // Negativo do quantil (perda)
    
    free(sorted);
    return var;
}

// CVaR (Conditional VaR) ou Expected Shortfall
double calcular_cvar(double* retornos, int n, double confianca) {
    double var = calcular_var(retornos, n, confianca);
    
    // Média dos retornos piores que VaR
    double soma = 0.0;
    int count = 0;
    
    for(int i = 0; i < n; i++) {
        if(retornos[i] < -var) {
            soma += retornos[i];
            count++;
        }
    }
    
    if(count == 0) return var;
    return -soma / count;
}

// Sharpe Ratio
double calcular_sharpe(double* retornos, int n, double taxa_livre_risco) {
    double retorno_medio = media(retornos, n);
    double vol = desvio_padrao(retornos, n);
    
    if(vol == 0) return 0.0;
    return (retorno_medio - taxa_livre_risco) / vol;
}
