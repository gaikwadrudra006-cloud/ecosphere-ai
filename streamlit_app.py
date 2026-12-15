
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
    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #064e3b, #16a34a);
            padding: 35px;
            border-radius: 18px;
            color: white;
            text-align: center;
        ">
            <h1>🌍 Welcome to EcoSphere AI</h1>
            <h3>Smart AI for a Greener Planet</h3>
            <p>Explore technology-powered ideas for a sustainable future.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.subheader("🌱 Our Mission")
    st.write(
        "EcoSphere AI encourages responsible environmental habits "
        "through educational tools for waste management, carbon "
        "awareness, biodiversity and water conservation."
    )

    st.subheader("🚀 Explore Our Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("♻️ Waste Recognition\n\nUpload a waste photo and get disposal guidance.")
        st.info("🌱 Carbon Calculator\n\nEstimate travel-related emissions.")

    with col2:
        st.info("🤖 Eco Assistant\n\nExplore prepared environmental answers.")
        st.info("💧 Water Conservation\n\nCalculate estimated water savings.")

    st.subheader("🎯 Our Environmental Goals")

    col1, col2, col3 = st.columns(3)

    col1.metric("Focus", "Waste")
    col2.metric("Focus", "Water")
    col3.metric("Focus", "Biodiversity")

    st.success(
        "Small actions can contribute to a healthier planet. "
        "Explore the tools using the sidebar."
    )

    st.caption(
        "EcoSphere AI is an educational prototype. "
        "Its calculators use illustrative estimates."
    )


elif page == "AI Eco Assistant":
    st.header("🌍 EcoSphere AI Assistant")
    st.write("Ask questions about protecting our planet!")

    question = st.text_input(
        "Enter your environmental question:"
    )

    if st.button("Get Eco Answer"):
        q = question.lower()

        answers = {
            "plastic": "Reduce single-use plastic. Carry reusable bags and bottles, and follow local recycling rules.",
            "water": "Save water by fixing leaks, turning off taps when not needed, and collecting rainwater where suitable.",
            "trees": "Trees support biodiversity, absorb carbon dioxide, and provide habitats. Protect existing trees and plant suitable native species.",
            "climate": "Climate change is driven mainly by greenhouse gas emissions. Saving energy and choosing lower-emission transport can help.",
            "pollution": "Reduce pollution by avoiding litter, using public transport where practical, and disposing of waste correctly.",
            "recycling": "Separate recyclable materials, keep them clean and dry, and follow your local recycling guidelines.",
            "energy": "Switch off unused lights and devices, use efficient appliances, and make the most of natural light.",
            "biodiversity": "Protect habitats, grow native plants, avoid disturbing wildlife, and reduce harmful pollution.",
            "compost": "Composting suitable food scraps and garden waste can reduce landfill waste and improve soil."
        }

        if not question.strip():
            st.warning("Please enter a question first.")
        else:
            found = False

            for keyword, answer in answers.items():
                if keyword in q:
                    st.success(answer)
                    found = True
                    break

            if not found:
                st.info(
                    "I don't have a prepared answer for that yet. "
                    "Try asking about plastic, water, trees, climate, "
                    "pollution, recycling, energy, biodiversity, or compost."
                )

    st.caption(
        "EcoSphere AI currently uses a prepared environmental knowledge base, "
        "not a live AI model."
    )


elif page == "Waste Classifier":
    st.header("♻️ Smart Waste Recognition")
    st.write("Upload a photo and select the material for recycling guidance.")

    uploaded_file = st.file_uploader(
        "Upload a waste image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        st.image(
            uploaded_file,
            caption="Uploaded waste image",
            use_container_width=True
        )

        waste_type = st.selectbox(
            "Choose the material visible in your image",
            [
                "Plastic",
                "Paper",
                "Glass",
                "Metal",
                "Organic waste",
                "Electronic waste"
            ]
        )

        guidance = {
            "Plastic": "Check the recycling symbol and local collection rules.",
            "Paper": "Keep clean and dry before recycling.",
            "Glass": "Use an approved glass recycling collection point.",
            "Metal": "Empty and rinse metal containers before recycling.",
            "Organic waste": "Consider composting suitable organic material.",
            "Electronic waste": "Use an authorized e-waste collection centre."
        }

        if st.button("Get Recycling Guidance"):
            st.success(guidance[waste_type])

        st.caption(
            "This prototype does not automatically identify image contents."
        )



elif page == "Carbon Calculator":
    st.header("🌱 Carbon Footprint Calculator")
    st.write("Estimate emissions from your daily travel.")

    distance = st.number_input(
        "Distance travelled (km)",
        min_value=0.0,
        max_value=1000.0,
        value=10.0
    )

    transport = st.selectbox(
        "Choose your transport",
        ["Car", "Motorbike", "Bus", "Train", "Bicycle / Walking"]
    )

    emission_factors = {
        "Car": 0.17,
        "Motorbike": 0.10,
        "Bus": 0.08,
        "Train": 0.04,
        "Bicycle / Walking": 0.0
    }

    if st.button("Calculate Travel Emissions"):
        emissions = distance * emission_factors[transport]

        st.metric(
            "Estimated CO₂ emissions",
            f"{emissions:.2f} kg"
        )

        st.caption(
            "Illustrative estimates only. Actual emissions vary "
            "by vehicle, fuel, occupancy and electricity source."
        )



elif page == "Trees & Biodiversity":
    st.header("🌳 Trees & Biodiversity")
    st.write("Explore trees and their environmental benefits.")

    tree_info = {
        "Neem": "Neem is a hardy tree valued for shade and its traditional uses.",
        "Banyan": "Banyan trees provide shelter and food for many birds and animals.",
        "Peepal": "Peepal trees support urban biodiversity and provide shade.",
        "Mango": "Mango trees provide fruit, shade and habitat for wildlife.",
        "Arjun": "Arjun is a native Indian tree often found near rivers."
    }

    selected_tree = st.selectbox(
        "Choose a tree",
        list(tree_info.keys())
    )

    st.subheader("🌿 About " + selected_tree)
    st.info(tree_info[selected_tree])

    st.subheader("How can we protect biodiversity?")
    st.markdown(
        "- Plant suitable native species.\n"
        "- Protect existing trees and habitats.\n"
        "- Avoid littering and pollution.\n"
        "- Support local wildlife."
    )


elif page == "Water Conservation":
    st.header("💧 Water Conservation")
    st.write("Explore simple ways to reduce water waste.")

    st.subheader("Daily Water Saving Calculator")

    people = st.number_input(
        "Number of people in your household",
        min_value=1,
        max_value=20,
        value=4
    )

    saving = st.number_input(
        "Estimated litres saved per person daily",
        min_value=0,
        max_value=100,
        value=10
    )

    if st.button("Calculate Water Savings"):
        daily = people * saving
        monthly = daily * 30

        st.metric("Daily water saved", f"{daily} litres")
        st.metric("Monthly water saved", f"{monthly} litres")

    st.subheader("💡 Water Saving Tips")

    tips = [
        "Turn off taps while brushing your teeth.",
        "Fix leaking taps and pipes.",
        "Use a bucket instead of a long shower where practical.",
        "Collect rainwater where permitted and suitable.",
        "Reuse suitable household water for plants.",
        "Water plants during cooler parts of the day."
    ]

    for tip in tips:
        st.write("✅ " + tip)

    st.caption(
        "Savings are estimates based on the values you enter."
    )

    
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

    
