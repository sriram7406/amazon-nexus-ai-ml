
import streamlit as st
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Amazon NexusAI",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# LOAD CUSTOM CSS
# ==========================================

css_path = Path(__file__).parent / "style.css"

if css_path.exists():
    css = css_path.read_text(encoding="utf-8")
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )

# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("🤖 Amazon NexusAI")
st.caption("Multi-Agent E-commerce Intelligence Platform")

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("NexusAI")
st.sidebar.caption("Intelligence Command Center")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Agent Monitoring",
        "Incident Analysis",
        "ML Predictions",
        "AI Recommendations",
        "Execution Logs"
    ]
)

st.sidebar.divider()
st.sidebar.success("System Online")

# ==========================================
# 1. OVERVIEW
# ==========================================

if page == "Overview":

    st.header("Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Agents", "10")
    col2.metric("Active Agents", "8")
    col3.metric("Incidents", "24")
    col4.metric("System Health", "98%")

    st.divider()

    st.subheader("Welcome to NexusAI")

    st.write(
        "Monitor autonomous AI agents, "
        "analyze incidents and view machine learning predictions."
    )

    st.info("Your AI operations command center is online.")

# ==========================================
# 2. AGENT MONITORING
# ==========================================

elif page == "Agent Monitoring":

    st.header("Agent Monitoring")

    agents = [
        {"name": "Order Agent", "status": "Running"},
        {"name": "Inventory Agent", "status": "Running"},
        {"name": "Pricing Agent", "status": "Idle"},
        {"name": "Recommendation Agent", "status": "Running"},
        {"name": "Fraud Detection Agent", "status": "Idle"}
    ]

    st.subheader("Agent Status")

    for agent in agents:

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.write("🤖 **" + agent["name"] + "**")

            with col2:

                if agent["status"] == "Running":
                    st.success("Running")
                else:
                    st.warning("Idle")

# ==========================================
# 3. INCIDENT ANALYSIS
# ==========================================

elif page == "Incident Analysis":

    st.header("Incident Analysis")
    st.subheader("Submit a New Incident")

    with st.form("incident_form"):

        product_name = st.text_input("Product Name")

        incident_type = st.selectbox(
            "Incident Type",
            [
                "Product Quality Issue",
                "Delivery Delay",
                "Payment Failure",
                "Inventory Shortage",
                "Fraud Alert"
            ]
        )

        description = st.text_area("Describe the Incident")

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High", "Critical"]
        )

        submitted = st.form_submit_button("Analyze Incident")

        if submitted:

            if product_name.strip() and description.strip():

                st.success("Incident submitted successfully!")

                st.write("Product:", product_name)
                st.write("Incident Type:", incident_type)
                st.write("Priority:", priority)
                st.write("Description:", description)

            else:
                st.error(
                    "Please enter the product name and description."
                )

# ==========================================
# 4. MACHINE LEARNING PREDICTIONS
# ==========================================

elif page == "ML Predictions":

    st.header("Machine Learning Predictions")

    st.subheader("Return Prediction")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Predicted Return Risk", "38%")
        st.warning("Medium Return Risk")

    with col2:
        st.metric("Prediction Confidence", "91%")
        st.success("Model Status: Active")

    st.divider()

    st.subheader("Inventory Prediction")

    col3, col4 = st.columns(2)

    with col3:
        st.metric("Predicted Stock Demand", "750 Units")

    with col4:
        st.metric("Inventory Risk", "High")
        st.error("Stock Replenishment Recommended")

    st.divider()

    st.subheader("Prediction Summary")

    st.write(
        "The sample model predicts a medium product return risk."
    )

    st.write(
        "Inventory demand is expected to increase."
    )

    st.info(
        "These are demonstration values. "
        "Actual ML models will be connected later."
    )

# ==========================================
# 5. AI RECOMMENDATIONS
# ==========================================

elif page == "AI Recommendations":

    st.header("AI Recommendations")

    st.subheader("Business Recommendations")

    recommendations = [
        (
            "Improve Product Quality",
            "Investigate products receiving repeated quality complaints."
        ),
        (
            "Optimize Inventory",
            "Increase stock for products with high predicted demand."
        ),
        (
            "Monitor Product Returns",
            "Identify products with high return rates and investigate reasons."
        ),
        (
            "Improve Customer Experience",
            "Monitor customer feedback and resolve complaints quickly."
        )
    ]

    for title, description in recommendations:

        with st.container(border=True):
            st.success("AI Recommendation: " + title)
            st.write(description)

    st.divider()

    st.subheader("Recommended Actions")

    st.checkbox("Investigate product quality issues")
    st.checkbox("Review inventory levels")
    st.checkbox("Analyze product return trends")
    st.checkbox("Monitor customer complaints")

    st.caption(
        "These are sample recommendations. "
        "The actual AI decision engine will be connected later."
    )

# ==========================================
# 6. EXECUTION LOGS
# ==========================================

elif page == "Execution Logs":

    st.header("Execution Logs")
    st.subheader("Agent Activity Logs")

    st.write("Monitor activities performed by NexusAI agents.")

    st.divider()

    logs = [
        {
            "time": "10:00 AM",
            "agent": "Order Agent",
            "activity": "Order processing completed",
            "status": "Success"
        },
        {
            "time": "10:05 AM",
            "agent": "Inventory Agent",
            "activity": "Inventory levels checked",
            "status": "Success"
        },
        {
            "time": "10:10 AM",
            "agent": "Pricing Agent",
            "activity": "Price optimization initiated",
            "status": "Pending"
        },
        {
            "time": "10:15 AM",
            "agent": "Recommendation Agent",
            "activity": "Product recommendations generated",
            "status": "Success"
        },
        {
            "time": "10:20 AM",
            "agent": "Fraud Detection Agent",
            "activity": "Transaction risk analysis completed",
            "status": "Success"
        }
    ]

    for log in logs:

        with st.container(border=True):

            col1, col2, col3 = st.columns([1, 2, 2])

            with col1:
                st.write("🕒", log["time"])

            with col2:
                st.write("🤖 **" + log["agent"] + "**")

            with col3:
                st.write(log["activity"])

                if log["status"] == "Success":
                    st.success("Success")
                else:
                    st.warning("Pending")

    st.divider()

    st.subheader("System Activity Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Activities", "5")
    col2.metric("Successful Activities", "4")
    col3.metric("Pending Activities", "1")

    st.info(
        "These are sample execution logs. "
        "Live agent activity tracking will be connected later."
    )
