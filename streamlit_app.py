
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EcoSphere AI",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071f18, #103d2b);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton button {
    background-color: #20a464;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌍 EcoSphere AI")
st.subheader("Smart AI for a Greener Planet")

st.write(
    "Explore environmental information, "
    "make sustainable choices and protect our planet."
)

st.sidebar.title("🌱 EcoSphere Menu")

page = st.sidebar.radio(
    "Choose a feature",
    [
        "Home",
        "AI Eco Assistant",
        "Waste Classifier",
        "Carbon Calculator",
        "Trees & Biodiversity",
        "Water Conservation",
        "Eco Dashboard"
    ]
)

if page == "Home":
    st.header("Welcome to EcoSphere AI!")
    st.write("Your digital companion for a sustainable future.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Main Goal", "Green Planet")
    col2.metric("Features", "6")
    col3.metric("Platform", "Eco AI")

    st.success("Small actions can create a big difference!")
    st.info("Explore the menu to discover all six features.")

elif page == "AI Eco Assistant":
    st.header("🤖 AI Eco Assistant")
    st.write("Ask an environmental question.")

    question = st.text_input("Enter your question")

    if st.button("Get Answer"):
        q = question.lower()

        if any(word in q for word in ["water", "save water"]):
            answer = "Turn off taps when not in use, fix leaks and collect rainwater."
        elif any(word in q for word in ["plastic", "waste"]):
            answer = "Reduce single-use plastic and separate recyclable materials."
        elif any(word in q for word in ["tree", "forest"]):
            answer = "Trees absorb carbon dioxide and provide habitats for wildlife."
        elif any(word in q for word in ["climate", "global warming"]):
            answer = "Climate change is a long-term change in Earth's climate. Saving energy and reducing emissions can help."
        elif any(word in q for word in ["energy", "electricity"]):
            answer = "Switch off unused lights and choose energy-efficient appliances."
        else:
            answer = "Try reducing waste, conserving water and choosing sustainable habits."

        st.success(answer)
        st.caption("EcoSphere knowledge assistant — not a live AI model.")

elif page == "Waste Classifier":
    st.header("♻️ Waste Classifier")
    st.write("Select an item to see general disposal guidance.")

    waste = st.selectbox(
        "Choose a waste item",
        ["Paper", "Plastic bottle", "Glass bottle",
         "Food scraps", "Metal can", "Battery", "Electronic waste"]
    )

    guidance = {
        "Paper": "Keep clean and dry. Put in paper recycling where accepted.",
        "Plastic bottle": "Empty it and check local plastic recycling rules.",
        "Glass bottle": "Separate it and use an approved glass collection point.",
        "Food scraps": "Consider composting suitable food scraps.",
        "Metal can": "Empty and rinse before recycling where accepted.",
        "Battery": "Take to an authorized battery collection point.",
        "Electronic waste": "Use an authorized e-waste collection centre."
    }

    if st.button("Classify Waste"):
        st.success(guidance[waste])

elif page == "Carbon Calculator":
    st.header("🌱 Carbon Footprint Calculator")
    st.write("A simple illustrative travel emissions estimate.")

    distance = st.number_input(
        "Travel distance per week (km)",
        min_value=0.0,
        value=50.0
    )

    transport = st.selectbox(
        "Transport type",
        ["Car", "Bus", "Motorcycle", "Train"]
    )

    factors = {
        "Car": 0.20,
        "Bus": 0.08,
        "Motorcycle": 0.10,
        "Train": 0.04
    }

    if st.button("Calculate Footprint"):
        weekly = distance * factors[transport]
        st.metric("Estimated weekly emissions", f"{weekly:.2f} kg CO₂")
        st.info("Illustrative estimates only. Actual emissions vary by vehicle, fuel and occupancy.")

elif page == "Trees & Biodiversity":
    st.header("🌳 Trees & Biodiversity")

    tree = st.selectbox(
        "Explore a tree",
        ["Neem", "Banyan", "Peepal", "Mango", "Teak"]
    )

    trees = {
        "Neem": "Known for its traditional uses and drought tolerance.",
        "Banyan": "Provides shade and habitat for many organisms.",
        "Peepal": "Supports birds, insects and other wildlife.",
        "Mango": "A fruit tree that provides food and habitat.",
        "Teak": "A tropical tree valued for its durable timber."
    }

    st.success(trees[tree])

    st.subheader("Why biodiversity matters")
    st.write("Healthy ecosystems support food webs, clean water and ecological balance.")

elif page == "Water Conservation":
    st.header("💧 Water Conservation")

    tips = [
        "Turn off taps when brushing your teeth.",
        "Repair leaking taps and pipes.",
        "Collect rainwater where permitted.",
        "Use water-efficient appliances.",
        "Water plants during cooler parts of the day.",
        "Reuse suitable household water for gardening."
    ]

    for tip in tips:
        st.write("💧 " + tip)

    
elif page == "Eco Dashboard":
    st.header("📊 Eco Dashboard")
    st.write("Explore environmental trends and activities.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Features", "6")
    col2.metric("Focus", "Sustainability")
    col3.metric("Mission", "Protect Earth")

    st.subheader("♻️ Monthly Recycling Statistics")

    recycling = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Recycling (kg)": [10, 14, 13, 18, 22, 25]
    }).set_index("Month")

    st.bar_chart(recycling)

    st.subheader("💧 Water Conservation Trends")

    water = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Water saved (litres)": [20, 24, 28, 30, 35, 40]
    }).set_index("Month")

    st.line_chart(water)

    st.subheader("🌱 Environmental Priorities")

    st.progress(100, text="Water conservation module")
    st.progress(100, text="Waste guidance module")
    st.progress(100, text="Biodiversity information module")

    st.info(
        "Chart values are illustrative sample data, "
        "not real environmental measurements."
    )

    st.header("📊 Eco Dashboard")

    st.write("Explore environmental facts and project goals.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Features", "6")
    col2.metric("Focus", "Sustainability")
    col3.metric("Mission", "Protect Earth")

    st.subheader("Our environmental priorities")

    st.progress(100, text="Water conservation module")
    st.progress(100, text="Waste guidance module")
    st.progress(100, text="Biodiversity information module")

    st.info("These indicators represent available project modules, not measured environmental impact.")

st.divider()
st.caption("🌍 EcoSphere AI | Smart AI for a Greener Planet")
