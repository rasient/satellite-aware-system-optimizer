import streamlit as st
import pandas as pd
from dataclasses import dataclass
from typing import Dict, List

st.set_page_config(
    page_title="Satellite-Aware System Optimizer",
    page_icon="🌍",
    layout="wide"
)

@dataclass
class UseCase:
    name: str
    signals: List[str]
    risks: List[str]
    interventions: List[str]

USE_CASES: Dict[str, UseCase] = {
    "Water retention / drought risk": UseCase(
        name="Water retention / drought risk",
        signals=["dry wetlands", "low vegetation cover", "runoff corridors", "fragmented retention areas"],
        risks=["fast runoff", "groundwater recharge failure", "irrigation stress", "urban heat amplification"],
        interventions=["restore wetlands", "add retention basins", "increase soil absorption", "slow runoff with landscape design"]
    ),
    "Precision irrigation": UseCase(
        name="Precision irrigation",
        signals=["irrigated vs non-irrigated field contrast", "crop stress", "soil moisture proxy", "field boundary patterns"],
        risks=["overwatering", "underwatering", "energy waste", "yield instability"],
        interventions=["sensor-guided irrigation", "subsurface drip irrigation", "weather-based scheduling", "field-zone prioritization"]
    ),
    "Energy infrastructure planning": UseCase(
        name="Energy infrastructure planning",
        signals=["solar farms", "wind corridors", "grid corridors", "land-use conflict zones"],
        risks=["grid congestion", "poor site selection", "land conflict", "storage mismatch"],
        interventions=["portfolio-based site planning", "storage co-location", "grid reinforcement", "land-use impact screening"]
    ),
    "Transport / logistics corridors": UseCase(
        name="Transport / logistics corridors",
        signals=["rail corridors", "ports", "logistics hubs", "road expansion", "industrial zones"],
        risks=["bottlenecks", "emission hotspots", "last-mile inefficiency", "land-use fragmentation"],
        interventions=["modal shift planning", "hub optimization", "rail electrification prioritization", "corridor impact assessment"]
    ),
}

WEIGHTS = {
    "signal_confidence": 0.30,
    "environmental_impact": 0.25,
    "economic_feasibility": 0.20,
    "coordination_complexity": 0.15,
    "implementation_speed": 0.10,
}

def score_system(signal_confidence, environmental_impact, economic_feasibility, coordination_complexity, implementation_speed):
    # coordination complexity is inverted because lower complexity is better
    return round(
        signal_confidence * WEIGHTS["signal_confidence"] +
        environmental_impact * WEIGHTS["environmental_impact"] +
        economic_feasibility * WEIGHTS["economic_feasibility"] +
        (100 - coordination_complexity) * WEIGHTS["coordination_complexity"] +
        implementation_speed * WEIGHTS["implementation_speed"],
        1
    )

def maturity_label(score):
    if score >= 75:
        return "High-priority / ready for deeper analysis"
    if score >= 55:
        return "Promising / needs validation"
    return "Uncertain / needs better data"

st.title("🌍 Satellite-Aware System Optimizer")
st.caption("Prototype: Earth Index-style pattern discovery + systems-thinking decision layer")

with st.sidebar:
    st.header("1. Define analysis")
    use_case_name = st.selectbox("Use case", list(USE_CASES.keys()))
    region = st.text_input("Region / location", "Velencei-tó, Hungary")
    uploaded = st.file_uploader("Upload reference image or screenshot", type=["png", "jpg", "jpeg"])
    st.info("Future plug-in: connect Earth Index or another geospatial API to search for visually similar satellite patterns.")

use_case = USE_CASES[use_case_name]

col1, col2 = st.columns([1, 1])
with col1:
    st.subheader("Reference pattern")
    if uploaded:
        st.image(uploaded, caption="Uploaded reference pattern", use_container_width=True)
    else:
        st.warning("Upload a satellite screenshot or field/reference image to document the pattern you want to analyze.")

with col2:
    st.subheader("System signals to look for")
    for s in use_case.signals:
        st.write(f"→ {s}")
    st.subheader("Likely system risks")
    for r in use_case.risks:
        st.write(f"⚠️ {r}")

st.divider()

st.header("2. Score the pattern")
cols = st.columns(5)
with cols[0]:
    signal_confidence = st.slider("Signal confidence", 0, 100, 70)
with cols[1]:
    environmental_impact = st.slider("Environmental impact", 0, 100, 75)
with cols[2]:
    economic_feasibility = st.slider("Economic feasibility", 0, 100, 55)
with cols[3]:
    coordination_complexity = st.slider("Coordination complexity", 0, 100, 60)
with cols[4]:
    implementation_speed = st.slider("Implementation speed", 0, 100, 50)

score = score_system(signal_confidence, environmental_impact, economic_feasibility, coordination_complexity, implementation_speed)
label = maturity_label(score)

m1, m2, m3 = st.columns(3)
m1.metric("System opportunity score", f"{score}/100")
m2.metric("Assessment", label)
m3.metric("Region", region)

st.progress(score / 100)

st.header("3. Recommended interventions")
priority = []
for i, intervention in enumerate(use_case.interventions, start=1):
    priority.append({
        "Priority": i,
        "Intervention": intervention,
        "Why it matters": use_case.risks[(i - 1) % len(use_case.risks)]
    })

recommendations = pd.DataFrame(priority)
st.dataframe(recommendations, use_container_width=True, hide_index=True)

st.header("4. Exportable system diagnosis")
diagnosis = f"""
Region: {region}
Use case: {use_case.name}

System opportunity score: {score}/100
Assessment: {label}

Observed / target signals:
{chr(10).join('- ' + s for s in use_case.signals)}

Main risks:
{chr(10).join('- ' + r for r in use_case.risks)}

Recommended interventions:
{chr(10).join('- ' + i for i in use_case.interventions)}

Interpretation:
This prototype treats satellite pattern discovery as an input layer, not the final answer.
The goal is to connect geospatial signals to system-level decisions: environmental impact,
economic feasibility, coordination complexity, and implementation speed.

Future Earth Index integration:
1. Select a reference pattern in Earth Index.
2. Search for visually similar patterns.
3. Export or record candidate locations.
4. Validate false positives with local knowledge or field data.
5. Use this app to prioritize interventions.
"""

st.text_area("Diagnosis", diagnosis, height=360)
st.download_button(
    "Download diagnosis as TXT",
    diagnosis,
    file_name="satellite_system_diagnosis.txt",
    mime="text/plain"
)

st.divider()
st.caption("Built as a prototype for Alexander Berg's systems-thinking app portfolio. This does not perform satellite image detection by itself yet; it structures the decision layer around Earth Index-style outputs.")
