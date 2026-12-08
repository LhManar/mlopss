
# =====================================================
# 1. IMPORTATION DES BIBLIOTHÈQUES
# =====================================================

import os
from typing import Literal

import mlflow
import mlflow.sklearn
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel


# =====================================================
# 2. CRÉATION DE L'APPLICATION FASTAPI
# =====================================================

app = FastAPI(
    title="API Churn",
    description="API de prédiction du départ des clients",
    version="1.0.0"
)


# =====================================================
# 3. CONFIGURATION DE MLFLOW
# =====================================================

TRACKING_URI = os.getenv(
    "MLFLOW_TRACKING_URI",
    "sqlite:///mlflow.db"
)

MODEL_URI = os.getenv(
    "MODEL_URI",
    "models:/churn-model@champion"
)


# =====================================================
# 4. CHARGEMENT DU MODÈLE MACHINE LEARNING
# =====================================================

mlflow.set_tracking_uri(TRACKING_URI)

model = mlflow.sklearn.load_model(MODEL_URI)

print(f"Modèle chargé depuis : {MODEL_URI}")


# =====================================================
# 5. DÉFINITION DES DONNÉES DU CLIENT
# =====================================================

class Client(BaseModel):

    age: int

    salaire: float

    abonnement: Literal[
        "Basique",
        "Standard",
        "Premium"
    ]

    anciennete: float

    consommation: float


# =====================================================
# 6. ROUTE HEALTH : VÉRIFICATION DE L'API
# =====================================================

@app.get("/health")
def health():

    return {
        "status": "ok"
    }


# =====================================================
# 7. ROUTE PREDICT : PRÉDICTION DU CHURN
# =====================================================

@app.post("/predict")
def predict(client: Client):

    # Étape 1 : Transformer les données en DataFrame
    ligne = pd.DataFrame([
        client.model_dump()
    ])

    # Étape 2 : Encoder la variable abonnement
    ligne = pd.get_dummies(ligne)

    # Étape 3 : Réorganiser les colonnes selon le modèle
    ligne = ligne.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Étape 4 : Effectuer la prédiction
    resultat = int(model.predict(ligne)[0])

    # Étape 5 : Retourner le résultat
    return {
        "churn": resultat,

        "message": (
            "Le client va partir"
            if resultat == 1
            else "Le client reste"
        )
    }


# =====================================================
# FIN DU CODE
# =====================================================
