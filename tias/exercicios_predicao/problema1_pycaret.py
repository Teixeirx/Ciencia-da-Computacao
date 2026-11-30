import os
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
from pycaret.classification import setup, compare_models, pull, predict_model

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

print("=== PROBLEMA 1 COM PYCARET: dados_predicao_modelos.csv ===")
df = pd.read_csv(os.path.join(BASE_DIR, "dados_predicao_modelos.csv"))

clf_setup = setup(
    data=df,
    target="Compro_Produto",
    train_size=0.7,
    session_id=42,
    normalize=True,
    verbose=False,
)

# Comparar todos os modelos com validação cruzada (10-fold por padrão), ordenando por F1
best_model = compare_models(sort="F1")
df_compare = pull()
df_compare.to_csv(os.path.join(BASE_DIR, "resultados_pycaret_problema1_cv.csv"), index=False)

print("\nTabela de Comparação (Validação Cruzada - Treino):")
print(df_compare[["Model", "Accuracy", "AUC", "Recall", "Prec.", "F1", "Kappa", "MCC"]].to_string(index=False))

# Avaliar o melhor modelo no conjunto de teste (holdout 30%)
pred_holdout = predict_model(best_model)
df_holdout_metrics = pull()
print("\nMétricas no Holdout (Teste) do Melhor Modelo:")
print(df_holdout_metrics.to_string(index=False))

y_true = pred_holdout["Compro_Produto"]
y_pred = pred_holdout["prediction_label"]
print("\nMatriz de Confusão (Holdout - Teste):")
print(confusion_matrix(y_true, y_pred))
print(f"Acurácia Holdout: {accuracy_score(y_true, y_pred):.4f}")
print(f"F1-Score Macro Holdout: {f1_score(y_true, y_pred, average='macro'):.4f}")
print(f"F1-Score Classe 1 Holdout: {f1_score(y_true, y_pred, average='binary'):.4f}")
print("\nRelatório de Classificação (Holdout - Teste):")
print(classification_report(y_true, y_pred, zero_division=0))
