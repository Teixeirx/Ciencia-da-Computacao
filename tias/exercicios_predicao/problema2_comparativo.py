import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)

# Modelos de classificação
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Carregar os dados
df = pd.read_csv(os.path.join(BASE_DIR, "dados_saude_predicao.csv"))
print("=== PROBLEMA 2: dados_saude_predicao.csv ===")
print(f"Total de linhas: {len(df)}, Colunas: {list(df.columns)}")
print("Distribuição da variável alvo (Risco_Internacao):")
print(df["Risco_Internacao"].value_counts())
print(df["Risco_Internacao"].value_counts(normalize=True).round(4))
print()

# 2. Features e variável alvo
features = ["Idade", "Pressao_Arterial", "Colesterol_Total", "Frequencia_Cardiaca_Max"]
target = "Risco_Internacao"

X = df[features]
y = df[target]

# 3. Divisão treino/teste com estratificação (70% treino / 30% teste)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# 4. Padronizar (necessário para SVM, KNN e Regressão Logística)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 5. Modelos de classificação (random_state=42 para reprodutibilidade)
modelos = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "KNN": KNeighborsClassifier(),
    "Naive Bayes": GaussianNB(),
    "SVM": SVC(random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
}

# 6. Treinar e avaliar em Treino e Teste
resultados = []

for nome, modelo in modelos.items():
    modelo.fit(X_train_scaled, y_train)

    y_pred_train = modelo.predict(X_train_scaled)
    y_pred_test = modelo.predict(X_test_scaled)

    acc_train = accuracy_score(y_train, y_pred_train)
    f1_macro_train = f1_score(y_train, y_pred_train, average="macro", zero_division=0)

    acc_test = accuracy_score(y_test, y_pred_test)
    f1_macro_test = f1_score(y_test, y_pred_test, average="macro", zero_division=0)
    f1_bin_test = f1_score(y_test, y_pred_test, average="binary", zero_division=0)
    prec_test = precision_score(y_test, y_pred_test, zero_division=0)
    rec_test = recall_score(y_test, y_pred_test, zero_division=0)

    resultados.append({
        "Modelo": nome,
        "Acuracia_Treino": acc_train,
        "F1_Macro_Treino": f1_macro_train,
        "Acuracia_Teste": acc_test,
        "F1_Macro_Teste": f1_macro_test,
        "F1_Classe1_Teste": f1_bin_test,
        "Precisao_Classe1_Teste": prec_test,
        "Recall_Classe1_Teste": rec_test,
        "Diff_Acuracia_Treino_Teste": acc_train - acc_test,
        "Diff_F1_Treino_Teste": f1_macro_train - f1_macro_test,
    })

    print(f"Modelo: {nome}")
    print(f"  [TREINO] Acurácia: {acc_train:.4f} | F1-Score (Macro): {f1_macro_train:.4f}")
    print("  [TREINO] Matriz de Confusão:")
    print(confusion_matrix(y_train, y_pred_train))
    print(f"  [TESTE]  Acurácia: {acc_test:.4f} | F1-Score (Macro): {f1_macro_test:.4f} | F1 (Classe 1): {f1_bin_test:.4f}")
    print("  [TESTE]  Matriz de Confusão:")
    print(confusion_matrix(y_test, y_pred_test))
    print("  [TESTE]  Relatório de Classificação:")
    print(classification_report(y_test, y_pred_test, zero_division=0))
    print("-" * 70)

# 7. Ranking final por F1-Score Macro no Teste
df_resultados = pd.DataFrame(resultados).sort_values(by="F1_Macro_Teste", ascending=False)
csv_path = os.path.join(BASE_DIR, "resultados_problema2.csv")
df_resultados.to_csv(csv_path, index=False)

print("\nRanking Final dos Modelos (Ordenado por F1-Score Macro no Teste):")
print(df_resultados[["Modelo", "Acuracia_Treino", "Acuracia_Teste", "F1_Macro_Treino", "F1_Macro_Teste", "Diff_F1_Treino_Teste"]].to_string(index=False))

# 8. Gráfico comparativo: Acurácia vs F1-Score (Teste) e Treino vs Teste
fig, axes = plt.subplots(1, 2, figsize=(15, 6))
index = np.arange(len(df_resultados))
bar_width = 0.35

# Gráfico 1: Acurácia vs F1-Score Macro (Teste)
axes[0].bar(index, df_resultados["Acuracia_Teste"], bar_width, label="Acurácia (Teste)", color="skyblue")
axes[0].bar(index + bar_width, df_resultados["F1_Macro_Teste"], bar_width, label="F1-Score Macro (Teste)", color="orange")
axes[0].set_xlabel("Modelo")
axes[0].set_ylabel("Pontuação")
axes[0].set_title("Problema 2 (Teste): Acurácia vs F1-Score Macro")
axes[0].set_xticks(index + bar_width / 2)
axes[0].set_xticklabels(df_resultados["Modelo"], rotation=45, ha="right")
axes[0].set_ylim(0, 1.08)
axes[0].legend()
axes[0].grid(axis="y", linestyle="--", alpha=0.7)

# Gráfico 2: F1-Score Macro Treino vs Teste (Análise de Overfitting)
axes[1].bar(index, df_resultados["F1_Macro_Treino"], bar_width, label="F1-Score Macro (Treino)", color="steelblue")
axes[1].bar(index + bar_width, df_resultados["F1_Macro_Teste"], bar_width, label="F1-Score Macro (Teste)", color="coral")
axes[1].set_xlabel("Modelo")
axes[1].set_ylabel("F1-Score Macro")
axes[1].set_title("Problema 2 (Overfitting): F1-Score Treino vs Teste")
axes[1].set_xticks(index + bar_width / 2)
axes[1].set_xticklabels(df_resultados["Modelo"], rotation=45, ha="right")
axes[1].set_ylim(0, 1.08)
axes[1].legend()
axes[1].grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
img_path = os.path.join(BASE_DIR, "grafico_problema2.png")
plt.savefig(img_path, dpi=150)
print(f"\nArquivos salvos: {csv_path} e {img_path}")
