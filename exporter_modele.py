
# =====================================================
# 1. IMPORTATION DES BIBLIOTHÈQUES
# =====================================================

import mlflow
import mlflow.sklearn


# =====================================================
# 2. CONNEXION À LA BASE DE DONNÉES MLFLOW
# =====================================================

mlflow.set_tracking_uri("sqlite:///mlflow.db")


# =====================================================
# 3. CHARGEMENT DU MODÈLE CHAMPION DEPUIS LE REGISTRY
# =====================================================

model = mlflow.sklearn.load_model(
    "models:/churn-model@champion"
)


# =====================================================
# 4. EXPORTATION DU MODÈLE DANS UN DOSSIER LOCAL
# =====================================================

mlflow.sklearn.save_model(
    model,
    path="model",
    serialization_format="cloudpickle"
)


# =====================================================
# 5. AFFICHAGE DU MESSAGE DE CONFIRMATION
# =====================================================

print("Champion exporté dans le dossier model/")

