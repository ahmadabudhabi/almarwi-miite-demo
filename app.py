import streamlit as st
import pandas as pd
import random
import plotly.express as px

st.image("logo.png", width=250)

st.markdown("## From Organic Resources to Smart Agriculture")

st.set_page_config(page_title="ALMARWI Smart Circular Dashboard", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f7fbf7 0%, #eef7f1 45%, #ffffff 100%);
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.08);
}

[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
}

h1, h2, h3 {
    color: #0b3d2e;
}

.stButton button {
    background-color: #00732f;
    color: white;
    border-radius: 10px;
    padding: 8px 18px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


st.title("ALMARWI | Smart Circular Agriculture System")
st.markdown("### AI-driven system transforming local organic resources into high-quality bio-based agricultural inputs")
st.caption("Transforming local organic resources into smart, traceable, and scalable agricultural solutions")

hadum = pd.read_csv("hadum_units.csv")
batches = pd.read_csv("production_batches.csv")

map_data = pd.DataFrame({
    "lat": [24.4539, 24.4180, 24.3700, 24.5200],
    "lon": [54.3773, 54.4500, 54.5200, 54.6500],
    "site": ["ALMARWI Pilot Hub", "Hadum Unit 01", "Partner Farm", "Restaurant Collection Node"]
})


col1, col2, col3, col4 = st.columns(4)

col1.metric("Active Hadum Units", len(hadum))
col2.metric("Organic Input Today (kg)", batches["input_kg"].sum())
col3.metric("Samadi Produced (L)", batches["samadi_liters"].sum())
col4.metric("Average Quality Score", round(batches["quality_score"].mean(), 1))

st.divider()

st.divider()
st.markdown("### System Flow")

st.write("""
Organic Resources → Hadum Collection → Processing System → Samadi Production → Farmer Application → Impact
""")

st.divider()

st.markdown("### 🇦🇪 Abu Dhabi Smart Circular Nodes")
st.caption("Demo map showing how ALMARWI can connect collection points, processing, and farms across Abu Dhabi.")

fig = px.scatter_mapbox(
    map_data,
    lat="lat",
    lon="lon",
    text="site",
    zoom=10,
    height=550
)

fig.update_traces(marker=dict(size=16, color="#00732f"))

# Network lines between nodes
line_pairs = [
    ("ALMARWI Pilot Hub", "Hadum Unit 01"),
    ("Hadum Unit 01", "Partner Farm"),
    ("Partner Farm", "Restaurant Collection Node"),
]

for start, end in line_pairs:
    start_point = map_data[map_data["site"] == start].iloc[0]
    end_point = map_data[map_data["site"] == end].iloc[0]

    fig.add_trace({
        "type": "scattermapbox",
        "lat": [start_point["lat"], end_point["lat"]],
        "lon": [start_point["lon"], end_point["lon"]],
        "mode": "lines",
        "line": {"width": 4, "color": "#00732f"},
        "showlegend": False,
    })

fig.update_layout(
    mapbox_style="open-street-map",
    title="ALMARWI Demo Network: Abu Dhabi Smart Circular Nodes",
    margin={"r":0,"t":40,"l":0,"b":0}
)

st.plotly_chart(fig, use_container_width=True)

st.info("""
AI Prediction Demo

Based on current Hadum fill levels and production batches, the system predicts:

- Next collection priority: Hadum Unit 03
- Estimated next Samadi output: 95-110 L
- Quality risk level: Low
- Recommended action: Schedule collection within 24 hours
""")

investor_mode = st.toggle("Investor View")

if investor_mode:
    st.markdown("### Investment Insight")
    st.info("""
    - Scalable decentralized system
    - Recurring revenue from production
    - Strong alignment with UAE circular economy strategy
    - Low operational cost per unit
    """)

st.divider()
st.markdown("### Scale the System")

hadum_units = st.slider("Number of Hadum Units", 1, 50, 5)
farms = st.slider("Number of Partner Farms", 1, 100, 10)

waste = hadum_units * 40
samadi = waste * 1.1
revenue = samadi * 3

st.success(
    f"Waste processed: {waste} kg/month\n"
    f"Samadi production: {round(samadi)} L/month\n"
    f"Estimated revenue: ${round(revenue)}"
)

st.divider()
st.markdown("### ROI Calculator")

units = st.slider("Number of Production Units", 1, 20, 3)

cost_per_unit = 5000
monthly_production = 8000
price_per_liter = 3

total_cost = units * cost_per_unit
monthly_revenue = units * monthly_production * price_per_liter
payback_months = round(total_cost / monthly_revenue, 1)

st.info(
    f"Total investment: ${total_cost}\n"
    f"Monthly revenue: ${monthly_revenue}\n"
    f"Estimated payback period: {payback_months} months"
)


st.subheader("Hadum Monitoring")
st.dataframe(hadum, use_container_width=True)

st.subheader("Factory in a Box - Quality Control")
def highlight_status(row):
    if "Urgent" in row["status"]:
        return ['background-color: #ff4d4d'] * len(row)
    elif "Recommended" in row["status"]:
        return ['background-color: #ffd11a'] * len(row)
    else:
        return ['background-color: #d2f8d2'] * len(row)

st.dataframe(hadum.style.apply(highlight_status, axis=1), use_container_width=True)
if st.button("Simulate Live Data"):
    hadum["fill_level"] = [random.randint(30, 95) for _ in range(len(hadum))]
    hadum["temperature"] = [random.randint(34, 52) for _ in range(len(hadum))]

    def update_status(fill):
        if fill >= 90:
            return "Urgent Collection"
        elif fill >= 75:
            return "Collection Recommended"
        else:
            return "Normal"

    hadum["status"] = hadum["fill_level"].apply(update_status)

    st.success("Live demo data updated successfully.")
    st.dataframe(hadum.style.apply(highlight_status, axis=1), use_container_width=True)

st.divider()

st.subheader("Samadi Recommendation Tool")

crop = st.selectbox("Select Crop", ["Tomato", "Cucumber", "Lettuce", "Pepper"])
dunums = st.number_input("Farm Size (Dunums)", min_value=1, value=5)
applications = st.number_input("Number of Applications", min_value=1, value=3)

recommended_liters = dunums * applications

st.info(f"""
🌱 Crop: {crop}  
📍 Farm Size: {dunums} dunums  
🔁 Applications: {applications}  

✅ Recommended: **{recommended_liters} Liters of Samadi**

📈 Expected Impact:
- Improved soil health
- Better crop performance
- Reduced chemical dependency
""")

st.divider()

st.subheader("Impact Snapshot")

waste_processed = batches["input_kg"].sum()
samadi_output = batches["samadi_liters"].sum()
farmers_supported = 12

st.write(f"Organic material processed: **{waste_processed} kg**")
st.write(f"Bio-based agricultural input produced: **{samadi_output} L**")
st.write(f"Farmers supported: **{farmers_supported}**")
st.write("Positioning: Smart circular system supporting food security, local production, and sustainable agriculture.")

st.divider()

st.markdown("### 🇦🇪 Supporting UAE Vision")
st.write("""
- Circular economy implementation
- Local production of agricultural inputs
- Food security enhancement
- AI-driven sustainable agriculture
- Reduced dependency on imported chemical inputs
""")

st.divider()

st.markdown("### MIITE Demo Message")
st.success("""
This MVP demonstrates how ALMARWI can digitally monitor organic resource collection, track bio-fertilizer production quality, and support farmers with simple data-driven recommendations.

It is a first step toward a scalable smart circular agriculture system in the UAE.
""")