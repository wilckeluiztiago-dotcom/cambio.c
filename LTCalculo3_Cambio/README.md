# LTCalculo3 - Sistema de Previsão de Câmbio USD/BRL

**Sistema avançado de previsão usando Equações Diferenciais Estocásticas e Modelagem Financeira de Alta Performance.**

Desenvolvido por: **Luiz Tiago Wilcke**

## Visão Geral

O **LTCalculo3** combina a performance bruta do C com a flexibilidade do Python para previsão de câmbio usando modelos estocásticos sofisticados.

## Biblioteca C (`libltcalculo3.so`)

### Módulos Implementados

1. **EDEs (Equações Diferenciais Estocásticas)**
   - Euler-Maruyama
   - Milstein (correção 2ª ordem)
   - Ornstein-Uhlenbeck (reversão à média)
   - Jump-Diffusion (Merton)

2. **Processos Estocásticos**
   - Movimento Browniano
   - Processos de Poisson
   - Gerador Box-Muller (Normal)

3. **GARCH**
   - Estimação de volatilidade
   - Modelagem GARCH(1,1)
   - Previsão de volatilidade

4. **Monte Carlo**
   - Simulações massivas (milhares de trajetórias)
   - Cálculo de intervalos de confiança
   - Quantis empíricos

5. **Calibração**
   - MLE (Maximum Likelihood Estimation)
   - Filtro de Kalman

6. **Análise de Risco**
   - VaR (Value at Risk)
   - CVaR (Conditional VaR)
   - Sharpe Ratio
   - Volatilidade realizada

## Aplicação Python

### Estrutura Modular

```
LTCalculo3_Cambio/
├── ltcalculo3/              # Biblioteca C
│   ├── ltcalculo3.h         # Headers
│   ├── edes.c               # Solvers de EDEs
│   ├── processos.c          # Processos estocásticos
│   ├── garch.c              # Volatilidade GARCH
│   ├── monte_carlo.c        # Simulações MC
│   ├── calibracao.c         # Estimação parâmetros
│   ├── analise.c            # Risco e estatísticas
│   ├── Makefile             # Build system
│   └── libltcalculo3.so     # Biblioteca compilada
├── python_modules/          # Módulos Python
│   ├── wrapper_c.py         # Interface ctypes (PORTUGUÊS)
│   ├── dados.py             # Coleta dados históricos
│   ├── modelagem.py         # Modelos estocásticos
│   └── visualizacao.py      # Gráficos e dashboard
├── main.py                  # Script principal
└── README.md
```

## Como Usar

### 1. Compilar Biblioteca C

```bash
cd ltcalculo3
make
cd ..
```

### 2. Executar Previsão

```bash
python3 main.py
```

### 3. Saídas Geradas

- `previsao_cambio.png` - Histórico + Previsão com IC 95%
- `distribuicao_final.png` - Distribuição probabilística final
- `analise_risco.png` - Métricas VaR, CVaR e Sharpe

## Modelos Implementados

### Modelo Geométrico Browniano (Black-Scholes)

```
dS/S = μ dt + σ dW
```

- **μ**: Drift (tendência)
- **σ**: Volatilidade
- **dW**: Incremento Browniano

### Modelo Ornstein-Uhlenbeck (Reversão à Média)

```
dX = θ(μ - X)dt + σ dW
```

- **θ**: Taxa de reversão
- **μ**: Nível de longo prazo

## Exemplo de Uso (Código)

```python
from modelagem import ModeloGeometricoBrowniano
from dados import obter_dados_historicos

# Carregar dados
df = obter_dados_historicos(dias=252)
preços = df['fechamento'].values

# Calibrar modelo
modelo = ModeloGeometricoBrowniano(preços)
modelo.calibrar()

# Previsão
resultado = modelo.prever(dias_futuros=30, n_simulacoes=5000)

print(f"Mediana 30d: {resultado['mediana'][29]:.2f}")
```

## Requisitos

- GCC (compilador C)
- Python 3.x
- NumPy
- Pandas
- Matplotlib

## Performance

- **Monte Carlo**: 5000 simulações x 60 dias em <2 segundos
- **Calibração MLE**: ~10ms para 252 observações
- **Backend C**: ~100x mais rápido que Python puro

## Autor

**Luiz Tiago Wilcke** - Biblioteca de Matemática Financeira Avançada
