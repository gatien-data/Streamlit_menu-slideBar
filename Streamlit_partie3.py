import streamlit as st
import pandas as pd
from streamlit_authenticator import Authenticate
from streamlit_option_menu import option_menu


df_comptes = pd.read_csv("donneesComptes.csv", sep=",")

donneesComptes = {'usernames':{}}
for _,row in df_comptes.iterrows():
    username = row["name"] 
    donneesComptes["usernames"][username] = {
        "name": row["name"],
        "password": row["password"],
        "email": row["email"],
        "failed_login_attempts": row["failed_login_attempts"],
        "logged_in": row["logged_in"],
        "role": row["role"]
    }

authenticator = Authenticate(
    donneesComptes,        # Les données des comptes
    "cookie name",         # Le nom du cookie, un str quelconque
    "cookie key",          # La clé du cookie, un str quelconque
    30,                    # Le nombre de jours avant que le cookie expire
)

authenticator.login()


if st.session_state["authentication_status"]:
  # accueil()
  
    
    with st.sidebar:
        st.write(f"Bienvenue {username}")
        authenticator.logout("Déconnexion") # Le bouton de déconnexion
        selection = option_menu(
            menu_title=None,
            options = ["Accueil", "Photos"]
            )
    if selection == "Accueil":
        st.title("Bienvenue sur ma page")
        st.image("coucou.jpg")
    if selection == "Photos":
        st.title("Photos de NewYork")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.image("Manhattan.jpg")
        with col2:
            st.image("Queens.jpg")
        with col3:
            st.image("Brooklyn.jpg")


elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")
elif st.session_state["authentication_status"] is None:
    st.warning('Les champs username et mot de passe doivent être remplie')

