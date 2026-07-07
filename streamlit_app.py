import streamlit as st
import base64
import os
import pandas as pd
from orchestrator import HomeHunterOrchestrator

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="HomeHunter AI",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------
# HELPER TO ENCODE BACKGROUND IMAGE
# -----------------------------
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return ""

bg_base64 = get_base64_image("housing_bg.png")

# -----------------------------
# CUSTOM LIGHT THEME WITH BACKGROUND CSS
# -----------------------------
st.markdown(f"""
<style>

/* App background - housing locality with light overlay */
.stApp {{
    background-image: linear-gradient(rgba(255, 255, 255, 0.65), rgba(255, 255, 255, 0.65)), url("data:image/png;base64,{bg_base64}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #0f172a;
}}

/* Floating main card container for maximum readability */
.block-container {{
    background-color: rgba(255, 255, 255, 0.96) !important;
    padding: 40px 50px !important;
    border-radius: 20px !important;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1) !important;
    margin-top: 40px !important;
    margin-bottom: 40px !important;
    max-width: 1000px !important;
}}

/* Main title */
.main-title {{
    text-align: center;
    font-size: 40px;
    font-weight: 800;
    color: #1e3a8a;
    margin-bottom: 5px;
}}

/* Subtitle */
.subtitle {{
    text-align: center;
    color: #475569;
    font-size: 17px;
    margin-bottom: 25px;
    font-weight: 600;
}}

/* Input label styling */
label, .stTextArea label {{
    color: #1e3a8a !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}}

/* Text area styling */
.stTextArea textarea {{
    background-color: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
    padding: 12px !important;
    font-size: 15px !important;
}}

/* Dataframe styling overrides for high legibility */
.stDataFrame div {{
    color: #0f172a !important;
}}

/* Buttons */
.stButton button {{
    background-color: #2563eb;
    color: white;
    font-weight: 700;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2);
}}

.stButton button:hover {{
    background-color: #1d4ed8;
    color: white !important;
    transform: scale(1.01);
    transition: 0.15s;
}}

/* Divider */
hr {{
    border-color: #cbd5e1;
}}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<div class='main-title'>🏠 HomeHunter AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Multi-Agent Real Estate Intelligence System</div>", unsafe_allow_html=True)

st.divider()

# -----------------------------
# INPUT SECTION
# -----------------------------
user_input = st.text_area(
    "Describe your ideal home",
    height=120,
    placeholder="e.g. 2 bedroom apartment in California under $800,000 near good schools"
)

search = st.button("🔍 Find Best Homes")

# -----------------------------
# EXECUTION
# -----------------------------
if search:

    with st.spinner("Running AI agents... analyzing properties, pricing, and recommendations"):
        query = user_input.strip()
        if not query:
            query = "2 bedroom apartment in California under $800,000 near good schools and public transport."

        orchestrator = HomeHunterOrchestrator()
        result = orchestrator.run(query)

    st.success("Analysis Complete 🎯")

    # Extract data from the orchestrator's response structure safely
    data = result.get("result", result)

    # -----------------------------
    # TABS
    # -----------------------------
    tab1, tab2, tab3, tab4 = st.tabs([
        "🧠 Planner",
        "🏘 Listings",
        "💰 Negotiation",
        "🤖 Recommendation"
    ])

    with tab1:
        st.markdown("### 🧠 Extracted Planner Requirements")
        planner_data = data.get("planner", {})
        
        budget_val = planner_data.get('budget', 'N/A')
        if isinstance(budget_val, (int, float)):
            budget_str = f"${budget_val:,}"
        else:
            budget_str = str(budget_val)
            
        constraints = planner_data.get('constraints', [])
        constraints_str = ", ".join(constraints) if isinstance(constraints, list) else str(constraints)
        
        st.write(f"**📍 Location:** {planner_data.get('location', 'N/A')}")
        st.write(f"**💰 Budget:** {budget_str}")
        st.write(f"**🏠 Property Type:** {str(planner_data.get('property_type', 'N/A')).title()}")
        st.write(f"**⚙️ Constraints:** {constraints_str}")
        st.write(f"**🎯 Search Strategy:** {planner_data.get('search_strategy', 'N/A')}")

    with tab2:
        st.markdown("### 🏘 Matching Properties")
        listings_data = data.get("listings", [])
        
        if listings_data:
            df_listings = pd.DataFrame(listings_data)
            # Reorder and rename columns for display
            cols_to_show = ["id", "city", "price", "bedrooms", "property_type", "school_score", "transit_score"]
            df_listings = df_listings[[c for c in cols_to_show if c in df_listings.columns]]
            df_listings.rename(columns={
                "id": "Property Number",
                "city": "City",
                "price": "Price ($)",
                "bedrooms": "Bedrooms",
                "property_type": "Property Type",
                "school_score": "School Rating (1-10)",
                "transit_score": "Transit Rating (1-10)"
            }, inplace=True)
            
            st.dataframe(df_listings, width="stretch", hide_index=True)
        else:
            st.warning("No listings found matching criteria.")

    with tab3:
        st.markdown("### 💰 Negotiation Analysis")
        neg_data = data.get("negotiation", [])
        
        if neg_data:
            df_neg = pd.DataFrame(neg_data)
            df_neg.rename(columns={
                "property": "Property",
                "listed_price": "Listed Price ($)",
                "recommended_offer": "Recommended Offer ($)",
                "strategy": "Suggested Strategy"
            }, inplace=True)
            
            st.dataframe(df_neg, width="stretch", hide_index=True)
        else:
            st.warning("No negotiation strategies generated.")

    with tab4:
        rec = data.get("recommendation", {})
        
        if isinstance(rec, dict) and "best_property" in rec:
            st.markdown(f"### 🏆 Best Property Pick: **{rec.get('best_property', 'N/A')}**")
            st.write(f"**Confidence Level:** `{rec.get('confidence', 'N/A').upper()}`")
            st.write(f"**Reasoning:** {rec.get('reason', 'N/A')}")
            
            st.markdown("#### 🔄 Tradeoffs & Comparisons")
            tradeoffs = rec.get("tradeoffs", [])
            if isinstance(tradeoffs, list):
                for t in tradeoffs:
                    st.write(f"- {t}")
            else:
                st.write(str(tradeoffs))
                
            st.markdown("#### 🤖 Advisor Recommendation")
            st.info(rec.get("explanation", "N/A"))
        else:
            st.markdown("### 🤖 Advisor Recommendation")
            st.write(str(rec))

    # -----------------------------
    # FOOTER ACTIONS
    # -----------------------------
    st.divider()

    if st.button("🔄 New Search"):
        st.rerun()
