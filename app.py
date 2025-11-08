# Application Streamlit : Analyse des salaires

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

# configuration de la page streamlit
st.set_page_config(page_title="Analyse des salaires ", layout="wide")

# st.set_config : configure des paramétres globaux de l'app streamlit

# layout = "wide" : demande un affichage large (utulise toute la largeur de la page)

# titre principal de l'application

st.title("tableau de bord interactif : Analyse de salaires des employés")

# telechargement du fichier
fichier = st.file_uploader(" importer un fichier csv contenant les salaires ", type=['csv'])

# st.files_uploader : widget qui permet à l'utulisateur d'uploader un fichier


if fichier is not None:

    # lecture du csv en DataFrame
    df = pd.read_csv(fichier)
    st.subheader("apperçu des données importées ")
    st.dataframe(df.head())  # afficher un tableau interactif dans l'app

    # Nettoyage basique  des données

    df['Salaire'] = pd.to_numeric(df['Salaire'], errors='coerce')
    df = df.dropna(subset=['Salaire'])

    # statistique descriptives

    st.subheader(" Statistique sur les salaires ")
    st.write(df['Salaire'].describe())  # Affiche proprement

    # widget : slider pour filtrer par seuil

    seuil = st.slider(
        "selectionner un seuil de salaire ",
        int(df['Salaire'].min()),
        int(df['Salaire'].max()),
        int(df['Salaire'].median())
    )

    st.markdown(f" Employés gaganant plus de **{seuil :,})**")

    df_filtre = df[df['Salaire'] > seuil]
    st.dataframe(df_filtre)


    # catégorisation (colonne caculéé)

    def catégorie_salaire(s):
        if s < 200000:
            return "faible revenu"
        elif s > 400000:
            return "Haut niveau"


    df['Catégorie'] = df['Salaire'].apply(catégorie_salaire)

    st.subheader("Répartition des Catégories de salaire ")
    st.bar_chart(df['Catégorie'].value_counts())

    # Histogramme avec seaborn / matplotlib

    st.subheader("distribution des salaires ")
    fig,ax= plt.subplots()
    sns.histplot(df['Salaire'], kde=True, ax=ax, color='orange')
    st.pyplot(fig)

    # Moyenne par département

    st.subheader("salaire moyen par département ")
    salaire_par_dept = df.groupby("Département")["Salaire"].mean().sort_values(ascending=False)
    st.bar_chart(salaire_par_dept)

    # creation de Bouton / Bouton de teléchargement
    st.download_button(
        "telécharger la liste filtrée (CSV)",
        df_filtre.to_csv(index=False).encode("utf-8"),
                         file_name='agents_filtres.csv',
                         mime='text/csv'
                         )

else:
         st.info(" importer un fichier CSV pour commencer l'analyse .")






