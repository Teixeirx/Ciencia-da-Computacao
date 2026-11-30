# Exercícios de Fixação: Comparativo de Modelos na Predição

Resolução completa dos exercícios propostos em [`7_exercicios.md`](https://github.com/alexandrezamberlan/tias/blob/main/3_predicao_previsao_codigos_exemplos/7_exercicios.md), utilizando `scikit-learn` (implementação manual baseada em `5_comparativo_modelos.py`) e `PyCaret` (`3.3.2`).

---

## 1. Estrutura dos Arquivos Gerados

- [`problema1_comparativo.py`](problema1_comparativo.py) — Treinamento, avaliação (treino e teste), ranking e gráficos do Problema 1 (`scikit-learn`).
- [`problema2_comparativo.py`](problema2_comparativo.py) — Treinamento, avaliação (treino e teste), ranking e gráficos do Problema 2 (`scikit-learn`).
- [`problema1_pycaret.py`](problema1_pycaret.py) — Reimplementação do Problema 1 com `PyCaret` (`compare_models` + avaliação no holdout).
- [`problema2_pycaret.py`](problema2_pycaret.py) — Reimplementação do Problema 2 com `PyCaret` (`compare_models` + avaliação no holdout).
- CSVs de resultados: [`resultados_problema1.csv`](resultados_problema1.csv), [`resultados_problema2.csv`](resultados_problema2.csv), [`resultados_pycaret_problema1_cv.csv`](resultados_pycaret_problema1_cv.csv), [`resultados_pycaret_problema2_cv.csv`](resultados_pycaret_problema2_cv.csv).
- Gráficos: [`grafico_problema1.png`](grafico_problema1.png) e [`grafico_problema2.png`](grafico_problema2.png).

---

## 2. Problema 1 — `dados_predicao_modelos.csv` (Propensão de Compra)

- **Total de amostras:** 250 linhas | **Features:** `Idade`, `Renda_Anual_K`, `Score_Credito`, `Pontuacao_Engajamento` | **Alvo:** `Compro_Produto`
- **Distribuição das classes:** Classe `0` = 151 (60,4%), Classe `1` = 99 (39,6%) — **base moderadamente desbalanceada**.
- **Divisão:** 70% treino (175 amostras) / 30% teste (75 amostras), estratificada (`random_state=42`), com padronização via `StandardScaler`.

### Resultados Comparativos (Treino vs. Teste — `scikit-learn`)

| Modelo | Acurácia Treino | Acurácia Teste | F1 Macro Treino | F1 Macro Teste | F1 Classe 1 (Teste) | Diferença F1 (Treino - Teste) |
|---|---:|---:|---:|---:|---:|---:|
| **Random Forest** | 1,0000 | **0,6933** | 1,0000 | **0,6514** | 0,5306 | +0,3486 |
| **Decision Tree** | 1,0000 | 0,6533 | 1,0000 | 0,6346 | **0,5517** | +0,3654 |
| **KNN** | 0,7771 | 0,6533 | 0,7606 | 0,6238 | 0,5185 | +0,1368 |
| **SVM** | 0,7771 | 0,6800 | 0,7452 | 0,6237 | 0,4783 | +0,1214 |
| **Logistic Regression** | 0,7086 | 0,6533 | 0,6803 | 0,6100 | 0,4800 | **+0,0703** |
| **Naive Bayes** | 0,7200 | 0,6533 | 0,6951 | 0,6100 | 0,4800 | +0,0851 |
| **Gradient Boosting** | 0,9943 | 0,6000 | 0,9940 | 0,5297 | 0,3478 | +0,4643 |

### Matrizes de Confusão de Destaque (Teste, $n = 75$)

- **Random Forest (melhor F1 Macro no teste):**
  - Treino: `[[106, 0], [0, 69]]` (100% de acerto no treino)
  - Teste: `[[39, 6], [17, 13]]` (acerta bem a classe `0`, mas deixa passar 17 de 30 compradores reais — Recall da classe `1` = 0,43)
- **Logistic Regression (menor diferença treino-teste):**
  - Treino: `[[88, 18], [33, 36]]`
  - Teste: `[[37, 8], [18, 12]]`

![Gráfico Problema 1](grafico_problema1.png)

---

## 3. Problema 2 — `dados_saude_predicao.csv` (Risco de Internação)

- **Total de amostras:** 250 linhas | **Features:** `Idade`, `Pressao_Arterial`, `Colesterol_Total`, `Frequencia_Cardiaca_Max` | **Alvo:** `Risco_Internacao`
- **Distribuição das classes:** Classe `0` = 125 (50,0%), Classe `1` = 125 (50,0%) — **base perfeitamente balanceada**.
- **Divisão:** 70% treino (175 amostras) / 30% teste (75 amostras), estratificada (`random_state=42`), com padronização via `StandardScaler`.

### Resultados Comparativos (Treino vs. Teste — `scikit-learn`)

| Modelo | Acurácia Treino | Acurácia Teste | F1 Macro Treino | F1 Macro Teste | F1 Classe 1 (Teste) | Diferença F1 (Treino - Teste) |
|---|---:|---:|---:|---:|---:|---:|
| **Naive Bayes** | 0,7657 | **0,8133** | 0,7656 | **0,8125** | **0,8000** | **-0,0469** |
| **Gradient Boosting** | 1,0000 | 0,7867 | 1,0000 | 0,7863 | 0,7778 | +0,2137 |
| **Logistic Regression** | 0,7657 | 0,7600 | 0,7657 | 0,7600 | 0,7632 | **+0,0058** |
| **Decision Tree** | 1,0000 | 0,7600 | 1,0000 | 0,7596 | 0,7692 | +0,2404 |
| **SVM** | 0,8171 | 0,7467 | 0,8171 | 0,7467 | 0,7467 | +0,0705 |
| **Random Forest** | 1,0000 | 0,7467 | 1,0000 | 0,7459 | 0,7324 | +0,2541 |
| **KNN** | 0,8000 | 0,6933 | 0,7998 | 0,6925 | 0,7089 | +0,1073 |

### Matrizes de Confusão de Destaque (Teste, $n = 75$)

- **Naive Bayes (melhor desempenho geral no teste):**
  - Treino: `[[65, 22], [19, 69]]`
  - Teste: `[[33, 5], [9, 28]]` (Precisão classe `1` = 0,85, Recall classe `1` = 0,76)
- **Gradient Boosting:**
  - Treino: `[[87, 0], [0, 88]]` (memorização total do treino)
  - Teste: `[[31, 7], [9, 28]]`

![Gráfico Problema 2](grafico_problema2.png)

---

## 4. Análise dos Resultados e Defesa ao Professor

### 4.1. Diagnóstico de Overfitting (Treino vs. Teste)
A matriz de confusão isolada (apenas no teste ou apenas no treino) **não** comprova overfitting: é necessário comparar o desempenho entre os conjuntos de **treinamento** e **teste**.
- **Sinais claros de overfitting:** Nos dois problemas, **Decision Tree**, **Random Forest** e **Gradient Boosting** atingiram **100% (ou 99,43%)** de acurácia e F1-Score no treinamento, zerando (ou quase zerando) os erros na matriz de confusão de treino. Contudo, no conjunto de teste, houve queda severa:
  - No Problema 1, o *Gradient Boosting* despencou de `0,9940` para `0,5297` no F1 Macro (queda de **46,4 pontos percentuais**); *Decision Tree* caiu 36,5 p.p. e *Random Forest* caiu 34,9 p.p. Isso ocorre porque a base possui apenas 175 exemplos de treino com ruído estatístico, permitindo que árvores sem poda/regularização memorizem o ruído.
  - No Problema 2, o mesmo padrão ocorreu com *Random Forest* (-25,4 p.p.), *Decision Tree* (-24,0 p.p.) e *Gradient Boosting* (-21,4 p.p.).
- **Modelos estáveis (boa generalização):** **Logistic Regression** e **Naive Bayes** apresentaram comportamento consistente entre treino e teste. No Problema 2, a *Logistic Regression* variou apenas `0,0058` entre treino (`0,7657`) e teste (`0,7600`), e o *Naive Bayes* chegou a performar melhor no teste (`0,8125`) do que no treino (`0,7656`), descartando overfitting.

### 4.2. Accuracy (Acurácia) vs. F1-Score
- **Accuracy (Acurácia):** Mede a proporção total de acertos sobre todas as predições $(\text{VP} + \text{VN}) / N$. É intuitiva, mas pode ser enganosa em bases desbalanceadas, pois um modelo que chuta apenas a classe majoritária já atinge a proporção dessa classe (no Problema 1, um classificador trivial teria **60,4%** de acurácia com **0%** de acerto nos compradores).
- **F1-Score:** É a média harmônica entre **Precisão** (dos que o modelo previu como positivos, quantos realmente eram) e **Recall / Sensibilidade** (dos positivos reais, quantos o modelo conseguiu encontrar):
  $$\text{F1} = 2 \cdot \frac{\text{Precisão} \cdot \text{Recall}}{\text{Precisão} + \text{Recall}}$$
  O **F1-Score Macro** calcula o F1 de cada classe separadamente e faz a média simples, dando o mesmo peso às classes `0` e `1`.
- **Qual métrica é mais adequada?**
  - **Problema 1:** **F1-Score (Macro ou da Classe 1)** é mais adequado, pois a base é desbalanceada (60,4% vs. 39,6%). Note que *SVM* teve 68,0% de acurácia, mas seu Recall na classe `1` foi de apenas `0,37` (F1 da classe `1` = `0,4783`), algo que a acurácia sozinha oculta.
  - **Problema 2:** Como a base é perfeitamente balanceada (50% vs. 50%), Acurácia e F1-Score Macro assumem valores praticamente idênticos. Ainda assim, em um problema de **saúde (risco de internação)**, o **F1-Score da classe `1`** (junto ao **Recall**) é mais informativo, porque um Falso Negativo (mandar para casa um paciente de alto risco) tem custo clínico muito superior a um Falso Positivo.

### 4.3. Defesa ao Professor: O treinamento surtiu efeito? Pode ir para produção?
- **Problema 1 (`dados_predicao_modelos.csv`):**
  - O treinamento surtiu efeito **limitado**. O melhor modelo no teste (*Random Forest*) alcançou `69,33%` de acurácia e `0,6514` de F1 Macro — apenas ~9 p.p. acima do baseline majoritário (`60,4%`) — com forte overfitting (100% no treino) e baixo Recall na classe `1` (`0,43`).
  - **Conclusão:** **Não está pronto para produção.** Seria necessário aplicar validação cruzada, regularização (limitar profundidade das árvores, `C` na regressão/SVM), ajuste de limiar (*threshold*) e coletar mais dados ou novas features antes de qualquer uso em produção.
- **Problema 2 (`dados_saude_predicao.csv`):**
  - O treinamento surtiu **bom efeito** e apresentou **capacidade real de generalização**. O **Naive Bayes** atingiu `81,33%` de acurácia e `0,8125` de F1 Macro no teste (+31,3 p.p. acima do acaso de 50%), sem sinais de overfitting, e a **Regressão Logística** manteve `76,00%` com estabilidade quase perfeita entre treino e teste.
  - **Conclusão:** **Naive Bayes** (ou modelos lineares regularizados) é um candidato viável como modelo inicial/triagem, mas antes de ir para produção hospitalar real exigiria validação externa em dados reais (não sintéticos), ajuste de *threshold* para elevar o Recall acima de 0,85–0,90 (minimizando Falsos Negativos) e auditoria clínica.

---

## 5. Reimplementação com PyCaret (`3.3.2`)

### 5.1. Papel e Configuração do PyCaret
- **Papel:** O PyCaret é uma biblioteca de *AutoML low-code* em Python que encapsula todo o fluxo de ciência de dados (`setup`, pré-processamento, normalização, divisão treino/teste estratificada, validação cruzada *k-fold*, treinamento paralelo de diversos algoritmos e comparação padronizada via `compare_models`).
- **Configuração:** Como o `PyCaret 3.3.2` requer Python 3.9–3.11, foi configurado um ambiente virtual dedicado em Python `3.11.18` (`.venv_pycaret`) com `setup(data=df, target=..., train_size=0.7, session_id=42, normalize=True, verbose=False)`.

### 5.2. Resultados do `compare_models(sort='F1')` (Validação Cruzada 10-Fold)

#### Problema 1 — Top Modelos no PyCaret (CV Treino)
| Ranking | Modelo (PyCaret) | Accuracy | AUC | Recall | Prec. | F1 (Classe 1) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **Ada Boost Classifier** | 0,7029 | 0,7090 | 0,6238 | 0,6264 | **0,6208** |
| 2 | Naive Bayes | 0,7141 | 0,7233 | 0,5357 | 0,7019 | 0,5961 |
| 3 | Logistic Regression | **0,7203** | **0,7366** | 0,5214 | **0,7213** | 0,5938 |
| 4 | Linear Discriminant Analysis | 0,7141 | 0,7351 | 0,5357 | 0,6877 | 0,5931 |
| 8 | Random Forest Classifier | 0,7085 | 0,6605 | 0,4643 | 0,6875 | 0,5416 |
| 10 | Gradient Boosting Classifier | 0,6454 | 0,6788 | 0,4786 | 0,5656 | 0,5090 |
| 12 | Decision Tree Classifier | 0,5987 | 0,5754 | 0,4762 | 0,4929 | 0,4777 |

- **Holdout (Teste 30%) do Melhor Modelo (`Ada Boost Classifier`):** Acurácia = `0,6133`, F1 Macro = `0,5769`, F1 Classe 1 = `0,4528`, Matriz de Confusão = `[[34, 11], [18, 12]]`.

#### Problema 2 — Top Modelos no PyCaret (CV Treino)
| Ranking | Modelo (PyCaret) | Accuracy | AUC | Recall | Prec. | F1 (Classe 1) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **Ridge Classifier** | **0,7598** | 0,8603 | **0,7750** | **0,7947** | **0,7645** |
| 2 | Linear Discriminant Analysis | **0,7598** | 0,8603 | **0,7750** | **0,7947** | **0,7645** |
| 3 | Logistic Regression | 0,7539 | **0,8606** | 0,7625 | 0,7901 | 0,7579 |
| 4 | Naive Bayes | 0,7373 | 0,8478 | 0,7639 | 0,7660 | 0,7413 |
| 7 | Random Forest Classifier | 0,7248 | 0,7952 | 0,7167 | 0,7519 | 0,7235 |
| 11 | Gradient Boosting Classifier | 0,6448 | 0,7552 | 0,6264 | 0,6765 | 0,6420 |
| 12 | Decision Tree Classifier | 0,6111 | 0,6118 | 0,5583 | 0,6268 | 0,5808 |

- **Holdout (Teste 30%) do Melhor Modelo (`Ridge Classifier`):** Acurácia = `0,7600`, F1 Macro = `0,7600`, F1 Classe 1 = `0,7632`, Matriz de Confusão = `[[28, 10], [8, 29]]`.

### 5.3. Comparação Crítica: Implementação Manual vs. PyCaret

1. **Os melhores modelos foram os mesmos?**
   - **Não exatamente.** No Problema 1, a implementação manual destacou *Random Forest* e *Decision Tree* no teste único, enquanto o PyCaret colocou *AdaBoost*, *Naive Bayes* e *Logistic Regression* no topo, rebaixando *Random Forest* (8º) e *Decision Tree* (12º). No Problema 2, o manual destacou *Naive Bayes* (0,8125 no teste) e *Gradient Boosting*, enquanto o PyCaret elegeu *Ridge Classifier* e *LDA* (seguidos de *Logistic Regression* e *Naive Bayes*), rebaixando *Gradient Boosting* para 11º.
2. **As métricas foram semelhantes? Houve diferenças significativas?**
   - Para modelos lineares/probabilísticos (*Logistic Regression*, *Naive Bayes*), as métricas ficaram na mesma faixa (~0,71–0,72 no P1; ~0,74–0,76 na CV do P2). Porém, para modelos baseados em árvore (*Decision Tree*, *Random Forest*, *Gradient Boosting*), houve **diferença significativa** no ranking: na CV do PyCaret eles caíram bastante porque a validação cruzada expôs a alta variância/overfitting dessas árvores em um dataset pequeno ($n = 250$).
3. **Por que os resultados podem ter sido diferentes?**
   - **Validação Cruzada (10-fold CV) vs. Holdout único:** O `compare_models` avalia a média de 10 dobras dentro dos 70% de treino, reduzindo a sorte/azar de um único split de 75 linhas.
   - **Critério de ordenação do F1:** No código manual ordenamos por `F1-Score Macro`; no PyCaret binário, a coluna `F1` refere-se ao F1 da classe positiva (`1`).
   - **Catálogo de modelos distinto:** O PyCaret inclui `AdaBoost`, `Ridge`, `LDA`, `QDA`, `Extra Trees` e usa `SGDClassifier` (`SVM - Linear Kernel`) em vez do `SVC` com kernel RBF.
   - **Divisão dos dados e pipeline:** O split interno com `session_id=42` no PyCaret difere do `train_test_split(..., random_state=42)` do `scikit-learn`.
4. **Qual abordagem é mais adequada para este tipo de problema?**
   - Para **exploração rápida, prototipagem e comparação justa** em bases tabulares pequenas como estas, o **PyCaret** é mais adequado, pois aplica validação cruzada automaticamente e evita conclusões apressadas baseadas em um único split (como aconteceu com a *Decision Tree* no Problema 1).
   - Já a **implementação manual com `scikit-learn`** é mais adequada quando há necessidade de **controle total** sobre hiperparâmetros, comparação explícita treino vs. teste (diagnóstico detalhado de overfitting), regras de negócio customizadas e deploy leve em produção. A combinação ideal é usar PyCaret para triagem inicial e `scikit-learn` para ajuste fino e produção.
