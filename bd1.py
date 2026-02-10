import streamlit as st
import random

st.set_page_config(
    page_title="Star Wars Character Sheet",
    layout="wide"
)

st.title(" Star Wars Character Generator")

# ------------------ DATA ------------------

NAMES = [
    "CT-9903", "CT-9904", "CT-9905", "CT-9906", "CT-9907",
    "Din Djarin", "Bo-Katan Kryze", "Sabine Wren",
    "Fennec Shand", "Boba Fett"
]

WEAPONS = [
    "Blaster Rifle", "Sniper Rifle", "Minigun",
    "Lightsaber", "Darksaber", "Bowcaster", "Electrostaff"
]

COMPANIONS = [
    "R2-D2", "BB-8", "BD-1", "Grogu",
    "Chewbacca", "Porg", "Loth-Cat", "Massiff"
]

VEHICLES = [
    "Speeder Bike", "Landspeeder", "AT-RT", "Tauntaun"
]

SHIPS = [
    "X-Wing", "TIE Fighter", "Millennium Falcon",
    "Slave I", "Razor Crest", "Star Destroyer"
]

GALAXIES = [
    "Coruscant", "Tatooine", "Hoth",
    "Outer Rim", "Unknown Regions", "Core Worlds"
]

# ------------------ USER INPUT ------------------

st.subheader(" Character Creation")

name = st.selectbox("Name (leave empty for random):", [""] + NAMES)
weapon = st.selectbox("Weapon:", [""] + WEAPONS)
companions = st.multiselect("Companions:", COMPANIONS)
vehicle = st.selectbox("Ground Transportation:", [""] + VEHICLES)
ship = st.selectbox("Ship:", [""] + SHIPS)
galaxy = st.selectbox("Galaxy of Origin:", [""] + GALAXIES)

# ------------------ GENERATE CHARACTER ------------------

if st.button(" Click to Reveal Character"):

    final_name = name if name else random.choice(NAMES)
    final_weapon = weapon if weapon else random.choice(WEAPONS)
    final_companions = companions if companions else random.sample(COMPANIONS, k=random.randint(1, 3))
    final_vehicle = vehicle if vehicle else random.choice(VEHICLES)
    final_ship = ship if ship else random.choice(SHIPS)
    final_galaxy = galaxy if galaxy else random.choice(GALAXIES)

    st.markdown("---")
    st.header("📄 STAR WARS CHARACTER SHEET")

    # ---- TOP INFO ----
    col1, col2, col3 = st.columns(3)
    col1.markdown(f"### 🧬 Name\n**{final_name}**")
    col2.markdown(f"### 🌌 Galaxy\n**{final_galaxy}**")
    col3.markdown(f"### ⚔️ Weapon\n**{final_weapon}**")

    st.markdown("---")

    # ---- SECOND ROW ----
    col1, col2, col3 = st.columns(3)
    col1.markdown("### 🤖 Companions")
    for c in final_companions:
        col1.write(f"- {c}")

    col2.markdown("### 🏍 Transportation")
    col2.write(final_vehicle)

    col3.markdown("### 🚀 Ship")
    col3.write(final_ship)

    st.markdown("---")
    st.markdown("🖨 **Tip:** You can print this page or save it as PDF from your browser.")
