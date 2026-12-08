
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="FRAUD GUARD AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# LOAD MODEL AND DATA
# ==================================================

@st.cache_resource
def load_model():
    return joblib.load("fraud_model.pkl")

@st.cache_data
def load_data():
    return pd.read_csv("dataset.csv")

model = load_model()
data = load_data()

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

.stApp {
    background:
    radial-gradient(circle at 80% 10%, #163d2d 0%, transparent 30%),
    radial-gradient(circle at 10% 90%, #10251d 0%, transparent 35%),
    linear-gradient(135deg, #050a08, #0b1510, #101c16);
    color: #dce9e3;
    font-family: 'Inter', sans-serif;
}

/* Main headings */

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
    color: #aaffca !important;
    letter-spacing: 1px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#07120d,#10251a);
    border-right: 1px solid #34734f;
}

section[data-testid="stSidebar"] * {
    color: #c7f5d9;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#173526,#0b1811);
    border: 1px solid #3d8a5c;
    border-radius: 15px;
    padding: 19px;
    box-shadow: 0 0 18px #00ff7720;
    transition: 0.3s;
}

div[data-testid="stMetric"]:hover {
    border-color: #75ffad;
    box-shadow: 0 0 25px #36ff8b55;
    transform: translateY(-3px);
}

div[data-testid="stMetricValue"] {
    color: #aaffc8;
    font-family: 'Orbitron', sans-serif;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(100deg,#1b704b,#64e6a1);
    color: #06150c;
    font-weight: 800;
    border: none;
    border-radius: 9px;
    transition: 0.3s;
}

.stButton > button:hover {
    box-shadow: 0 0 20px #4cff9b;
    transform: translateY(-2px);
}

/* Inputs */

div[data-baseweb="input"] input,
div[data-baseweb="select"] * {
    background-color: #102019 !important;
    color: #dffff0 !important;
}

/* Dataframe */

div[data-testid="stDataFrame"] {
    border: 1px solid #34734f;
    border-radius: 13px;
    box-shadow: 0 0 20px #00ff7715;
}

/* Divider */

hr {
    border-color: #315c46;
}

/* Animated glow */

@keyframes glow {
    0% { box-shadow: 0 0 5px #42ff9b30; }
    50% { box-shadow: 0 0 25px #42ff9b65; }
    100% { box-shadow: 0 0 5px #42ff9b30; }
}

.system-banner {
    border: 1px solid #42b979;
    border-radius: 14px;
    padding: 20px;
    background: linear-gradient(110deg,#10291e,#14231d,#0b1712);
    animation: glow 3s infinite;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.markdown("""
<div style="text-align:center;padding:15px 0;">
<h1 style="font-size:25px;color:#aaffca;">
🛡️ FRAUD GUARD
</h1>
<p style="font-size:10px;color:#77b995;letter-spacing:2px;">
ADVANCED SECURITY SYSTEM
</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "SYSTEM NAVIGATION",
    [
        "COMMAND CENTER",
        "LIVE MONITOR",
        "ANALYZE TRANSACTION",
        "MODEL INTELLIGENCE"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="
background:#10251a;
padding:15px;
border-radius:10px;
border:1px solid #34734f;
">
<p style="color:#7dffb0;">● SYSTEM ONLINE</p>
<p style="font-size:12px;">AI ENGINE: RANDOM FOREST</p>
<p style="font-size:12px;">SECURITY: EDUCATIONAL MODE</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.caption("FRAUD GUARD AI • 2026")

# ==================================================
# MAIN HEADER
# ==================================================

st.markdown("""
<div class="system-banner">
<h1 style="font-size:35px;margin:0;">
FRAUD GUARD AI
</h1>
<p style="color:#83d9a7;letter-spacing:3px;">
NEXT-GENERATION FINANCIAL SECURITY INTELLIGENCE
</p>
</div>
""", unsafe_allow_html=True)

# ==================================================
# COMMAND CENTER
# ==================================================

if page == "COMMAND CENTER":

    st.subheader("◈ COMMAND CENTER")
    st.caption("SYSTEM OVERVIEW / TRANSACTION INTELLIGENCE")

    total = len(data)
    fraud_count = int(data["is_fraud"].sum())
    safe_count = total - fraud_count

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("TOTAL RECORDS", total)
    col2.metric("SAFE RECORDS", safe_count)
    col3.metric("FLAGGED RECORDS", fraud_count)
    col4.metric("MODEL", "ACTIVE")

    st.markdown("---")

    # CHARTS

    st.markdown("### ◈ ANALYTICS CENTER")

    c1, c2 = st.columns(2)

    with c1:

        fig = px.pie(
            names=["SAFE", "FLAGGED"],
            values=[safe_count, fraud_count],
            hole=0.68,
            title="TRANSACTION CLASS DISTRIBUTION",
            color_discrete_sequence=["#42d392", "#e67e59"]
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#dffff0",
            title_font_color="#aaffca"
        )

        st.plotly_chart(fig, use_container_width=True)

    with c2:

        fig2 = px.histogram(
            data,
            x="amount",
            color="is_fraud",
            title="TRANSACTION AMOUNT ANALYSIS",
            color_discrete_map={
                0: "#42d392",
                1: "#e67e59"
            }
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#dffff0",
            title_font_color="#aaffca"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    # TRANSACTION RECORDS

    st.markdown("""
    <div class="system-banner">
        <h2 style="color:#aaffca;margin:0;">
        ◈ TRANSACTION INTELLIGENCE
        </h2>
        <p style="color:#80b99a;margin:8px 0 0 0;">
        TRANSACTION DATABASE / SECURITY CLASSIFICATION
        </p>
    </div>
    """, unsafe_allow_html=True)

    search = st.text_input(
        "⌕ SEARCH TRANSACTION ID",
        placeholder="Enter TXN001..."
    )

    f1, f2 = st.columns(2)

    with f1:
        filter_status = st.selectbox(
            "FILTER STATUS",
            ["ALL TRANSACTIONS", "SAFE", "FLAGGED"]
        )

    with f2:
        sort_option = st.selectbox(
            "SORT BY",
            ["DEFAULT", "HIGHEST AMOUNT", "LOWEST AMOUNT"]
        )

    display_data = data.copy()

    if search:
        display_data = display_data[
            display_data["transaction_id"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if filter_status == "SAFE":
        display_data = display_data[
            display_data["is_fraud"] == 0
        ]

    elif filter_status == "FLAGGED":
        display_data = display_data[
            display_data["is_fraud"] == 1
        ]

    if sort_option == "HIGHEST AMOUNT":
        display_data = display_data.sort_values(
            "amount", ascending=False
        )

    elif sort_option == "LOWEST AMOUNT":
        display_data = display_data.sort_values(
            "amount", ascending=True
        )

    # COLOUR STATUS

    def status_colour(value):
        if value == 1:
            return (
                "background-color:#54251f;"
                "color:#ff9b83;font-weight:bold;"
            )
        return (
            "background-color:#123d2c;"
            "color:#80ffc0;font-weight:bold;"
        )

    styled_data = (
        display_data.style
        .map(status_colour, subset=["is_fraud"])
        .format({
            "amount": "₹{:,.2f}",
            "account_age_days": "{} days"
        })
        .set_properties(**{
            "background-color": "#101d17",
            "color": "#d9f5e5",
            "border-color": "#254c38",
            "padding": "12px",
            "font-size": "13px"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#1b4933"),
                    ("color", "#aaffcc"),
                    ("font-weight", "bold"),
                    ("padding", "13px")
                ]
            }
        ])
    )

    st.dataframe(
        styled_data,
        use_container_width=True,
        hide_index=True,
        height=450
    )

    st.caption(
        f"DISPLAYING {len(display_data)} TRANSACTION RECORDS"
    )

    st.info(
        "Dataset labels are synthetic educational examples, "
        "not verified real-world fraud findings."
    )

# ==================================================
# LIVE MONITOR
# ==================================================

elif page == "LIVE MONITOR":

    st.subheader("◈ LIVE TRANSACTION MONITOR")
    st.caption("SIMULATED MONITORING ENVIRONMENT")

    col1, col2, col3 = st.columns(3)

    col1.metric("MONITORED RECORDS", len(data))
    col2.metric(
        "SAFE RECORDS",
        int((data["is_fraud"] == 0).sum())
    )
    col3.metric(
        "FLAGGED RECORDS",
        int((data["is_fraud"] == 1).sum())
    )

    st.markdown("### TRANSACTION FEED")

    st.dataframe(
        data.sort_values("amount", ascending=False),
        use_container_width=True,
        height=450
    )

    if st.button("↻ REFRESH SIMULATION"):
        st.rerun()

    st.info(
        "This is a dataset-based simulation. "
        "It does not receive live banking transactions."
    )

# ==================================================
# ANALYZE TRANSACTION
# ==================================================

elif page == "ANALYZE TRANSACTION":

    st.subheader("◈ AI TRANSACTION ANALYZER")
    st.caption("MACHINE LEARNING PREDICTION INTERFACE")

    with st.form("transaction_form"):

        c1, c2 = st.columns(2)

        with c1:

            amount = st.number_input(
                "TRANSACTION AMOUNT (₹)",
                min_value=1.0,
                value=1500.0,
                step=100.0
            )

            transaction_type = st.selectbox(
                "TRANSACTION TYPE",
                ["shopping", "transfer", "food", "withdrawal"]
            )

            account_age = st.number_input(
                "ACCOUNT AGE (DAYS)",
                min_value=1,
                value=365
            )

        with c2:

            transactions = st.number_input(
                "TRANSACTIONS IN LAST 24 HOURS",
                min_value=0,
                value=2
            )

            location_match = st.selectbox(
                "LOCATION MATCH",
                ["Yes", "No"]
            )

        submitted = st.form_submit_button(
            "◈ ANALYZE TRANSACTION"
        )

    if submitted:

        location_value = 1 if location_match == "Yes" else 0

        input_data = pd.DataFrame([{
            "amount": amount,
            "transaction_type": transaction_type,
            "account_age_days": account_age,
            "transactions_last_24h": transactions,
            "location_match": location_value
        }])

        prediction = model.predict(input_data)[0]

        probability = model.predict_proba(input_data)[0][1]

        st.markdown("---")
        st.markdown("### ◈ AI ANALYSIS RESULT")

        st.metric(
            "MODEL FRAUD SCORE",
            f"{probability * 100:.2f}%"
        )

        st.progress(float(probability))

        if prediction == 1:
            st.error("⚠️ MODEL FLAG: HIGHER RISK")
        else:
            st.success("✓ MODEL FLAG: LOWER RISK")

        st.caption(
            "This is an educational model prediction, not proof of fraud. "
            "Do not use it to approve, reject, or block real payments."
        )

# ==================================================
# MODEL INTELLIGENCE
# ==================================================

elif page == "MODEL INTELLIGENCE":

    st.subheader("◈ MODEL INTELLIGENCE")
    st.caption("MACHINE LEARNING ENGINE INFORMATION")

    c1, c2, c3 = st.columns(3)

    c1.metric("ALGORITHM", "RANDOM FOREST")
    c2.metric("ESTIMATORS", "100")
    c3.metric("TRAINING DATA", len(data))

    st.markdown("---")

    st.markdown("### MODEL ARCHITECTURE")

    features = [
        "Transaction amount",
        "Transaction type",
        "Account age",
        "Transactions in last 24 hours",
        "Location match"
    ]

    for feature in features:
        st.write("🟢", feature)

    st.markdown("---")

    st.markdown("### MODEL INFORMATION")

    st.write("Algorithm: Random Forest Classifier")
    st.write("Encoding: One Hot Encoding")
    st.write("Training data: Synthetic educational dataset")
    st.write("Model file: fraud_model.pkl")

    st.info(
        "This project demonstrates machine learning concepts. "
        "Its synthetic dataset is not suitable for real-world "
        "financial decisions."
    )

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown("""
<div style="
text-align:center;
padding:20px;
color:#75b995;
letter-spacing:2px;
">
FRAUD GUARD AI • CYBERSECURITY INTELLIGENCE • 2026
<br><br>
<span style="font-size:10px;color:#527b65;">
POWERED BY PYTHON • STREAMLIT • MACHINE LEARNING
</span>
</div>
""", unsafe_allow_html=True)
