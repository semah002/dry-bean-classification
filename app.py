import streamlit as st
import pandas as pd
import joblib

@st.cache_resource
def charger_modele():
    return joblib.load("model.joblib")

model = charger_modele()

st.title("Classification des haricots secs")

st.write("Saisir les caractéristiques du haricot puis cliquer sur Prédire.")

Area = st.number_input("Area", min_value=0.0)
Perimeter = st.number_input("Perimeter", min_value=0.0)
MajorAxisLength = st.number_input("MajorAxisLength", min_value=0.0)
MinorAxisLength = st.number_input("MinorAxisLength", min_value=0.0)

AspectRation = st.number_input("AspectRation", min_value=0.0)
Eccentricity = st.number_input("Eccentricity", min_value=0.0)
ConvexArea = st.number_input("ConvexArea", min_value=0.0)
EquivDiameter = st.number_input("EquivDiameter", min_value=0.0)

Extent = st.number_input("Extent", min_value=0.0)
Solidity = st.number_input("Solidity", min_value=0.0)
roundness = st.number_input("roundness", min_value=0.0)
Compactness = st.number_input("Compactness", min_value=0.0)

ShapeFactor1 = st.number_input("ShapeFactor1", min_value=0.0)
ShapeFactor2 = st.number_input("ShapeFactor2", min_value=0.0)
ShapeFactor3 = st.number_input("ShapeFactor3", min_value=0.0)
ShapeFactor4 = st.number_input("ShapeFactor4", min_value=0.0)

if st.button("Prédire"):

    X = pd.DataFrame([{
        "Area": Area,
        "Perimeter": Perimeter,
        "MajorAxisLength": MajorAxisLength,
        "MinorAxisLength": MinorAxisLength,
        "AspectRation": AspectRation,
        "Eccentricity": Eccentricity,
        "ConvexArea": ConvexArea,
        "EquivDiameter": EquivDiameter,
        "Extent": Extent,
        "Solidity": Solidity,
        "roundness": roundness,
        "Compactness": Compactness,
        "ShapeFactor1": ShapeFactor1,
        "ShapeFactor2": ShapeFactor2,
        "ShapeFactor3": ShapeFactor3,
        "ShapeFactor4": ShapeFactor4
    }])

    prediction = model.predict(X)

    st.success(
        f"Variété prédite : {prediction[0]}"
    )

st.info(
    "Ce modèle constitue une aide à la décision et peut commettre des erreurs, notamment entre certaines variétés proches."
)