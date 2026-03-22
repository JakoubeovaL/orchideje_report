import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# === 1. KONFIGURACE ===
st.set_page_config(page_title="Report Orchideje Liberec", layout="wide")

# === 2. DATA (Pevně definovaná tabulka) ===
data = [
    ["Vanda coerulea", 24, 16.5, 17.5, 5.5, 650, 12, 90, 55, -1.8, "Asie (Indie, Barma, Thajsko)"],
    ["Miltonia clowesii", 26, 21, 18, 12, 195, 40, 84, 76, 5.5, "Jihovýchodní Brazílie"],
    ["Coelogyne nervosa", 21, 18, 12, 6.5, 220, 25, 82, 62, -1.2, "Jižní Indie (Nilgiri)"],
    ["Coelogyne barbata", 24, 16, 17.5, 6, 525, 15, 92, 70, -1.5, "Asie (Indie, Barma, Čína)"],
    ["Zygopetalum triste", 25, 21, 16, 9, 270, 12, 80, 55, 3.5, "Brazílie (Minas Gerais)"]
]

columns = [
    "name", "temp_day_summer", "temp_day_winter",
    "temp_night_summer", "temp_night_winter",
    "rain_summer", "rain_winter",
    "humidity_summer", "humidity_winter",
    "min_temp", "origin"
]
df = pd.DataFrame(data, columns=columns)

# === 3. SIDEBAR (VÝBĚR) ===
st.sidebar.header("🌱 Výběr druhu")
# Klíčový řádek: zde se ukládá vybraná rostlina do proměnné 'selected'
selected = st.sidebar.selectbox("Vyberte rostlinu ze seznamu:", df["name"])

# Tady kód najde řádek v tabulce, který odpovídá vybranému jménu
plant_data = df[df["name"] == selected].iloc[0]

# === 4. HLAVNÍ OBSAH ===
st.title(f"🌿 Klimatická karta: {plant_data['name']}")
st.write(f"**Původ:** {plant_data['origin']}")
st.markdown("---")

# METRIKY - Používáme standardní 'st.metric' pro maximální čitelnost
# Hodnoty se mění DYNAMICKY podle proměnné 'plant_data'
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(label="❄️ Absolutní minimum", value=f"{plant_data['min_temp']} °C")
with c2:
    st.metric(label="🌡️ Denní průměr (Léto)", value=f"{plant_data['temp_day_summer']} °C")
with c3:
    st.metric(label="💧 Vlhkost (Léto)", value=f"{plant_data['humidity_summer']} %")
with c4:
    st.metric(label="🌧️ Srážky (Léto)", value=f"{plant_data['rain_summer']} mm")

st.markdown("---")

# === 5. GRAFICKÁ ANALÝZA ===
# Vytvoření dvou grafů nad sebou
fig = make_subplots(
    rows=2, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.15,
    subplot_titles=("Teplotní režim (°C)", "Srážkový úhrn (mm)")
)

x_labels = ['Léto', 'Zima']

# 1. Graf: Teploty (Výrazná oranžová a modrá)
fig.add_trace(go.Scatter(
    x=x_labels,
    y=[plant_data["temp_day_summer"], plant_data["temp_day_winter"]],
    name="Den", line=dict(color='#FF4B4B', width=5), mode='lines+markers+text',
    text=[f"{plant_data['temp_day_summer']}°C", f"{plant_data['temp_day_winter']}°C"],
    textposition="top center"
), row=1, col=1)

fig.add_trace(go.Scatter(
    x=x_labels,
    y=[plant_data["temp_night_summer"], plant_data["temp_night_winter"]],
    name="Noc", line=dict(color='#1C83E1', width=5), mode='lines+markers+text',
    text=[f"{plant_data['temp_night_summer']}°C", f"{plant_data['temp_night_winter']}°C"],
    textposition="bottom center"
), row=1, col=1)

# 2. Graf: Srážky (Sytě zelená)
fig.add_trace(go.Bar(
    x=x_labels,
    y=[plant_data["rain_summer"], plant_data["rain_winter"]],
    name="Srážky", marker_color='#006400',
    text=[f"{plant_data['rain_summer']} mm", f"{plant_data['rain_winter']} mm"],
    textposition='outside'
), row=2, col=1)

# Vzhled grafu - Bílé pozadí, černé popisky
fig.update_layout(
    height=600,
    template="plotly_white",
    showlegend=True,
    margin=dict(t=50, b=20)
)

st.plotly_chart(fig, use_container_width=True)

# === 6. ANALÝZA PRO PRÁCI ===
diff = plant_data["temp_day_summer"] - plant_data["temp_night_summer"]
st.info(f"💡 **Poznámka pro pěstitele:** Rozdíl mezi denní a noční teplotou v létě je **{diff} °C**. ")

st.markdown("---")
st.caption("© 2026 Botanická zahrada Liberec | Lucie Jakouběová")