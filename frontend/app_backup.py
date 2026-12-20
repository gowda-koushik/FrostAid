

import streamlit as st
from datetime import datetime
import plotly.express as px
import pandas as pd

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="FrostAid | Command Centre",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>
    /* MAIN APPLICATION */
    .stApp {
        background: #080e18;
        color: #e8f1fa;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 2.5rem;
        max-width: 1500px;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1726, #091321);
        border-right: 1px solid #1b2c40;
    }

    [data-testid="stSidebar"] * {
        color: #dce8f5;
    }

    /* BRANDING */
    .brand {
        font-size: 29px;
        font-weight: 850;
        letter-spacing: 2px;
        color: #eaf6ff;
    }

    .brand span {
        color: #35c8f2;
    }

    .subtitle {
        color: #8298b2;
        font-size: 11px;
        letter-spacing: 1.5px;
    }

    /* HEADINGS */
    h1, h2, h3, h4 {
        color: #edf6ff !important;
        letter-spacing: 0.3px;
    }

    h3 {
        font-weight: 700;
    }

    /* TOP HEADER */
    .top-panel {
        background: linear-gradient(110deg, #10243a, #101a2a);
        border: 1px solid #23405a;
        border-radius: 16px;
        padding: 28px;
        margin-bottom: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.18);
    }

    .top-panel h1 {
        margin: 0;
        font-size: 32px;
    }

    .top-panel p {
        color: #9db3ca;
        margin-bottom: 0;
    }

    /* METRIC CARDS */
    .metric-card {
        background: linear-gradient(145deg, #122238, #0e1928);
        border: 1px solid #263e57;
        border-radius: 14px;
        padding: 21px;
        min-height: 130px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.18);
        transition: all 0.2s ease;
    }

    .metric-card:hover {
        border-color: #35c8f2;
        transform: translateY(-3px);
        box-shadow: 0 8px 22px rgba(53,200,242,0.10);
    }

    .metric-label {
        color: #91a8c1;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.4px;
        text-transform: uppercase;
    }

    .metric-value {
        font-size: 34px;
        font-weight: 800;
        margin-top: 13px;
        color: #eff8ff;
    }

    .metric-note {
        color: #7892ad;
        font-size: 12px;
        margin-top: 5px;
    }

    /* SECTION LABELS */
    .section-label {
        color: #35c8f2;
        font-size: 12px;
        letter-spacing: 1.8px;
        font-weight: 800;
        margin: 30px 0 15px 0;
    }

    /* INFORMATION PANELS */
    .status-panel {
        background: linear-gradient(145deg, #122238, #0e1928);
        border: 1px solid #263e57;
        border-radius: 14px;
        padding: 21px;
        margin-bottom: 12px;
        box-shadow: 0 5px 18px rgba(0,0,0,0.15);
    }

    .status-panel h4 {
        font-size: 16px;
        font-weight: 700;
    }

    .status-dot {
        color: #f5b942;
        font-size: 13px;
    }

    /* STREAMLIT METRICS */
    div[data-testid="stMetric"] {
        background: #101c2c;
        border: 1px solid #263e57;
        padding: 17px;
        border-radius: 13px;
    }

    [data-testid="stMetricValue"] {
        color: #edf6ff;
    }

    /* DIVIDERS */
    hr {
        border-color: #20344a !important;
        opacity: 0.8;
    }

    /* BUTTONS */
    .stButton > button {
        background: #102b40;
        color: #35c8f2;
        border: 1px solid #28617b;
        border-radius: 9px;
        font-weight: 700;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        background: #17415b;
        border-color: #35c8f2;
        color: #ffffff;
    }

    /* INPUT FIELDS */
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stTextArea"] textarea {
        background: #101c2c;
        color: #e8f1fa;
        border: 1px solid #263e57;
        border-radius: 8px;
    }

    /* EXPANDERS */
    [data-testid="stExpander"] {
        background: #101c2c;
        border: 1px solid #263e57;
        border-radius: 10px;
    }

    /* TABLES */
    [data-testid="stDataFrame"] {
        border: 1px solid #263e57;
        border-radius: 10px;
        overflow: hidden;
    }

    /* HIDE FOOTER */
    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------
# BACKEND API CONNECTION
# ---------------------------------

import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

# Dashboard refresh control
if st.sidebar.button("🔄 Refresh Dashboard", use_container_width=True):
    st.rerun()

try:
    response = requests.get(
        f"{API_URL}/requests",
        timeout=5
    )

    response.raise_for_status()

    api_data = response.json()
    emergency_requests = api_data.get("emergency_requests", [])

    backend_connected = True
    last_updated = datetime.now().strftime("%d %b %Y, %I:%M:%S %p")
    connection_error = None

except requests.exceptions.RequestException as error:
    emergency_requests = []
    backend_connected = False
    last_updated = "Unavailable"
    connection_error = str(error)



# ---------------------------------
# SIDEBAR
# ---------------------------------
with st.sidebar:

    st.markdown("""
    <div class="brand">FROST<span>AID</span> ❄</div>
    <div class="subtitle">WINTER EMERGENCY INTELLIGENCE</div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("COMMAND NAVIGATION")



if page == "Command Dashboard":

    st.markdown("## FROSTAID | INTELLIGENCE COMMAND")
    st.caption(
        "Unified situational awareness, emergency risk monitoring "
        "and response intelligence."
    )

    if not backend_connected:

        st.error("Backend connection unavailable.")

    elif not emergency_requests:

        st.info("No emergency records available.")

    else:

        import pandas as pd

        # ---------------------------------
        # 1. COMMAND CENTRE METRICS
        # ---------------------------------

        total_cases = len(emergency_requests)

        critical_cases = sum(
            1 for item in emergency_requests
            if item.get("priority") == "Critical"
        )

        high_cases = sum(
            1 for item in emergency_requests
            if item.get("priority") == "High"
        )

        active_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") in [
                "Under Review", "In Progress"
            ]
        )

        resolved_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") == "Resolved"
        )

        unassigned_cases = sum(
            1 for item in emergency_requests
            if not (item.get("assigned_team") or "").strip()
            and item.get("response_status") != "Resolved"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("TOTAL EMERGENCIES", total_cases)
        col2.metric("CRITICAL CASES", critical_cases)
        col3.metric("HIGH PRIORITY", high_cases)

        col4, col5, col6 = st.columns(3)

        col4.metric("ACTIVE RESPONSES", active_cases)
        col5.metric("RESOLVED CASES", resolved_cases)
        col6.metric("UNASSIGNED CASES", unassigned_cases)

        st.markdown("---")

        # ---------------------------------
        # 2. EMERGENCY RISK DISTRIBUTION
        # ---------------------------------

        st.markdown("### Emergency Risk Intelligence")

        priority_order = [
            "Critical", "High", "Medium", "Low"
        ]

        priority_counts = {
            priority: sum(
                1 for item in emergency_requests
                if item.get("priority") == priority
            )
            for priority in priority_order
        }

        priority_df = pd.DataFrame({
            "Priority": list(priority_counts.keys()),
            "Emergency Cases": list(priority_counts.values())
        })

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### Priority Distribution")

            st.bar_chart(
                priority_df.set_index("Priority")
            )

        with col2:

            st.markdown("#### Emergency Area Distribution")

            area_counts = {}

            for item in emergency_requests:

                area = item.get("area", "Unknown")

                area_counts[area] = (
                    area_counts.get(area, 0) + 1
                )

            area_df = pd.DataFrame({
                "Area": list(area_counts.keys()),
                "Emergencies": list(area_counts.values())
            })

            st.bar_chart(
                area_df.set_index("Area")
            )

        st.markdown("---")

        # ---------------------------------
        # 3. AI URGENCY INTELLIGENCE
        # ---------------------------------

        st.markdown("### AI Urgency Intelligence")

        urgency_counts = {
            "Critical": 0,
            "High": 0,
            "Medium": 0,
            "Low": 0,
            "Not Available": 0
        }

        for item in emergency_requests:

            urgency = item.get("predicted_urgency")

            if urgency in urgency_counts:
                urgency_counts[urgency] += 1
            else:
                urgency_counts["Not Available"] += 1

        urgency_df = pd.DataFrame({
            "Predicted Urgency": list(urgency_counts.keys()),
            "Cases": list(urgency_counts.values())
        })

        st.bar_chart(
            urgency_df.set_index("Predicted Urgency")
        )

        st.caption(
            "AI urgency predictions are model outputs and should "
            "be considered alongside the rule-based priority assessment."
        )

        st.markdown("---")

        # ---------------------------------
        # 4. RESOURCE SHORTAGE INTELLIGENCE
        # ---------------------------------

        st.markdown("### Resource Shortage Intelligence")

        resource_labels = {
            "blankets": "Blankets",
            "winter_clothing": "Winter Clothing",
            "temporary_shelter": "Temporary Shelter",
            "shelter_repair": "Shelter Repair",
            "heating_support": "Heating Support",
            "waterproofing_support": "Waterproofing Support"
        }

        resource_gaps = []

        for key, label in resource_labels.items():

            recommended = 0
            allocated = 0

            for item in emergency_requests:

                recommendations = (
                    item.get("resource_recommendations") or {}
                )

                allocations = (
                    item.get("allocated_resources") or {}
                )

                if not isinstance(allocations, dict):
                    allocations = {}

                if recommendations.get(key) is True:

                    recommended += 1

                    try:
                        quantity = float(
                            allocations.get(key, 0) or 0
                        )
                    except (TypeError, ValueError):
                        quantity = 0

                    if quantity > 0:
                        allocated += 1

            resource_gaps.append({
                "Resource": label,
                "Recommended Cases": recommended,
                "Cases With Allocation": allocated,
                "Unallocated Cases": recommended - allocated
            })

        resource_df = pd.DataFrame(resource_gaps)

        st.dataframe(
            resource_df,
            use_container_width=True,
            hide_index=True
        )

        total_resource_gaps = sum(
            item["Unallocated Cases"]
            for item in resource_gaps
        )

        if total_resource_gaps:

            st.warning(
                f"{total_resource_gaps} recommended resource "
                "allocations are not yet recorded."
            )

        else:

            st.success(
                "All recommended resource categories have "
                "recorded allocations."
            )

        st.markdown("---")

        # ---------------------------------
        # 5. OPERATIONAL ALERT CENTRE
        # ---------------------------------

        st.markdown("### Operational Alert Centre")

        for item in emergency_requests:

            status = item.get("response_status", "Pending")

            if status == "Resolved":
                continue

            priority = item.get("priority", "Unknown")

            team = (
                item.get("assigned_team") or ""
            ).strip()

            if priority == "Critical":

                st.error(
                    f"CRITICAL: Emergency #{item.get('id')} | "
                    f"{item.get('area')} | Immediate attention required."
                )

            elif priority == "High":

                st.warning(
                    f"HIGH PRIORITY: Emergency #{item.get('id')} | "
                    f"{item.get('area')} | Monitor response progress."
                )

            if not team:

                st.warning(
                    f"UNASSIGNED: Emergency #{item.get('id')} | "
                    f"{item.get('area')} | No response team assigned."
                )

        # ---------------------------------
        # 6. RESPONSE TEAM OVERVIEW
        # ---------------------------------

        st.markdown("---")
        st.markdown("### Response Team Overview")

        team_summary = {}

        for item in emergency_requests:

            team = (
                item.get("assigned_team") or "Unassigned"
            ).strip()

            if team not in team_summary:

                team_summary[team] = {
                    "Total Cases": 0,
                    "Active Cases": 0,
                    "Resolved Cases": 0
                }

            team_summary[team]["Total Cases"] += 1

            if item.get("response_status") in [
                "Under Review", "In Progress"
            ]:
                team_summary[team]["Active Cases"] += 1

            if item.get("response_status") == "Resolved":
                team_summary[team]["Resolved Cases"] += 1

        team_df = pd.DataFrame([
            {
                "Response Team": team,
                **stats
            }
            for team, stats in team_summary.items()
        ])

        st.dataframe(
            team_df,
            use_container_width=True,
            hide_index=True
        )

        # ---------------------------------
        # 7. COMMAND CENTRE FOOTER
        # ---------------------------------

        st.markdown("---")

        st.caption(
            "FrostAid Intelligence Command | "
            "Live data from emergency records | "
            "AI-assisted decision support"
        )

    # ---------------------------------
    # SIDEBAR NAVIGATION
    # ---------------------------------

    page = st.radio(
        "Navigation",
        [
            "Command Dashboard",
            "Overview",
            "Live Emergencies",
            "Emergency Map",
            "Resource Intelligence",
            "Response Operations",
            "Analytics"
        ],
        label_visibility="collapsed"
    )
    # ---------------------------------
    # PAGE ROUTING
    # ---------------------------------

    if page == "Command Dashboard":

        st.title("FrostAid Intelligence Command")
        st.info("Command Dashboard is ready.")

    elif page == "Overview":
        pass

    elif page == "Live Emergencies":
        pass

    elif page == "Emergency Map":
        pass

    elif page == "Resource Intelligence":
        pass

    elif page == "Response Operations":
        pass

    elif page == "Analytics":
        pass

# ---------------------------------
# PAGE HEADER
# ---------------------------------
st.markdown("""
<div class="top-panel">
    <h1>Emergency Command Centre</h1>
    <p>Monitor winter emergencies. Understand risks. Coordinate response.</p>
</div>
""", unsafe_allow_html=True)



# ---------------------------------
# OVERVIEW PAGE
# ---------------------------------
if page == "Overview":

    st.markdown("### OPERATIONAL OVERVIEW")
    st.caption("Live emergency statistics from FrostAid database.")

    # ---------------------------------
    # 1. DASHBOARD STATISTICS
    # ---------------------------------

    col1, col2, col3, col4 = st.columns(4)

    total_requests = len(emergency_requests)

    critical_cases = sum(
        1 for item in emergency_requests
        if str(item.get("priority", "")).lower() == "critical"
    )

    high_priority = sum(
        1 for item in emergency_requests
        if str(item.get("priority", "")).lower() == "high"
    )

    active_areas = len(set(
        item.get("area")
        for item in emergency_requests
        if item.get("area")
    ))

    if backend_connected:
        metrics = [
            (col1, "TOTAL REQUESTS", total_requests, "Records received"),
            (col2, "CRITICAL CASES", critical_cases, "Critical priority"),
            (col3, "HIGH PRIORITY", high_priority, "High priority"),
            (col4, "ACTIVE AREAS", active_areas, "Affected locations")
        ]
    else:
        metrics = [
            (col1, "TOTAL REQUESTS", "—", "Backend disconnected"),
            (col2, "CRITICAL CASES", "—", "Backend disconnected"),
            (col3, "HIGH PRIORITY", "—", "Backend disconnected"),
            (col4, "ACTIVE AREAS", "—", "Backend disconnected")
        ]

    for col, label, value, note in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")


    # ---------------------------------
    # 2. LIVE EMERGENCY MONITORING
    # ---------------------------------

    st.markdown(
        '<div class="section-label">LIVE EMERGENCY MONITORING</div>',
        unsafe_allow_html=True
    )

    # LIVE DATA STATUS
    status_col1, status_col2, status_col3 = st.columns(3)

    with status_col1:
        st.metric(
            "BACKEND STATUS",
            "ONLINE" if backend_connected else "OFFLINE"
        )

    with status_col2:
        st.metric(
            "RECORDS LOADED",
            len(emergency_requests)
        )

    with status_col3:
        st.metric(
            "MONITORING STATUS",
            "ACTIVE" if backend_connected else "PAUSED"
        )

    if backend_connected:
        st.success("Live data feed connected. Emergency monitoring is active.")
    else:
        st.error("Backend unavailable. Live emergency data cannot be fetched.")


    # ---------------------------------
    # EMERGENCY PRIORITY DISTRIBUTION
    # ---------------------------------

    st.markdown("### Emergency Priority Distribution")

    priority_levels = ["Critical", "High", "Medium", "Low"]

    priority_counts = {
        level: sum(
            1 for item in emergency_requests
            if str(item.get("priority", "")).upper() == level.upper()
        )
        for level in priority_levels
    }

    priority_chart_data = [
        {"Priority": level, "Cases": priority_counts[level]}
        for level in priority_levels
    ]

    st.bar_chart(
        priority_chart_data,
        x="Priority",
        y="Cases",
        horizontal=True
    )

    st.caption(
        "Distribution of emergency cases by calculated priority level."
    )

    # ---------------------------------
    # EMERGENCY SEVERITY DONUT CHART
    # ---------------------------------

    st.markdown("#### Severity Breakdown")

    donut_data = [
        {"Priority": level, "Cases": count}
        for level, count in priority_counts.items()
        if count > 0
    ]

    if donut_data:

        fig = px.pie(
            donut_data,
            names="Priority",
            values="Cases",
            hole=0.65,
            color="Priority",
            color_discrete_map={
                "Critical": "#ff4545",
                "High": "#ffa532",
                "Medium": "#35c8f2",
                "Low": "#35d69a"
            }
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(
            showlegend=True,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#dce8f5"),
            height=350,
            margin=dict(t=20, b=20, l=10, r=10),
            annotations=[
                dict(
                    text=f"<b>{len(emergency_requests)}</b><br>CASES",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                    font=dict(size=19, color="#ffffff")
                )
            ]
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    else:
        st.info("No emergency data available for severity analysis.")



    # ---------------------------------
    # EMERGENCY RISK INTELLIGENCE
    # ---------------------------------

    st.markdown("---")
    st.markdown("### Emergency Risk Intelligence")

    critical_cases = [
        item for item in emergency_requests
        if str(item.get("priority", "")).upper() == "CRITICAL"
    ]

    high_cases = [
        item for item in emergency_requests
        if str(item.get("priority", "")).upper() == "HIGH"
    ]

    if emergency_requests:

        highest_risk_case = max(
            emergency_requests,
            key=lambda item: item.get("priority_score", 0)
        )

        vulnerable_people = sum(
            item.get("elderly_count", 0)
            + item.get("children_under_5", 0)
            for item in emergency_requests
        )

        risk_col1, risk_col2, risk_col3 = st.columns(3)

        with risk_col1:
            st.metric(
                "CRITICAL CASES",
                len(critical_cases)
            )

        with risk_col2:
            st.metric(
                "HIGH PRIORITY CASES",
                len(high_cases)
            )

        with risk_col3:
            st.metric(
                "VULNERABLE PEOPLE",
                vulnerable_people
            )

        st.markdown("#### Highest Risk Location")

        st.warning(
            f"Priority Area: {highest_risk_case.get('area', 'Unknown')} | "
            f"Score: {highest_risk_case.get('priority_score', 0)}/100"
        )

        st.caption(
            "Response teams should review the highest-scoring case first. "
            "This is a decision-support indicator, not an automatic dispatch."
        )

    else:
        st.info("No emergency cases available for risk analysis.")



    # ---------------------------------
    # 3. LIVE EMERGENCY MONITORING
    # ---------------------------------

    left, right = st.columns([1.4, 1])

    left, right = st.columns([1.4, 1])

    with left:

        st.markdown("#### Latest Emergency Cases")

        if emergency_requests:

            latest_cases = sorted(
                emergency_requests,
                key=lambda item: item.get("id", 0),
                reverse=True
            )[:4]

            for item in latest_cases:

                priority = str(
                    item.get("priority", "Unknown")
                ).upper()

                if priority == "CRITICAL":
                    priority_color = "#ff4545"
                    priority_bg = "rgba(255,69,69,0.10)"

                elif priority == "HIGH":
                    priority_color = "#ffa532"
                    priority_bg = "rgba(255,165,50,0.10)"

                elif priority == "MEDIUM":
                    priority_color = "#35c8f2"
                    priority_bg = "rgba(53,200,242,0.10)"

                else:
                    priority_color = "#35d69a"
                    priority_bg = "rgba(53,214,154,0.10)"

                st.markdown(
                    f"""
<div style="background:linear-gradient(145deg,#122238,#0e1928);border:1px solid #263e57;border-left:5px solid {priority_color};border-radius:12px;padding:22px;margin-bottom:15px;box-shadow:0 5px 18px rgba(0,0,0,0.18);">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;">
        <h4 style="margin:0;">{item.get("area", "Unknown Area")}</h4>
        <span style="color:{priority_color};background:{priority_bg};padding:6px 12px;border-radius:20px;font-size:12px;font-weight:800;white-space:nowrap;">● {priority}</span>
    </div>
    <div style="color:#91a8c1;margin-top:16px;font-size:14px;">
        Temperature: <strong>{item.get("temperature", "N/A")} °C</strong>
        &nbsp; | &nbsp;
        Priority Score: <strong>{item.get("priority_score", "N/A")}/100</strong>
    </div>
</div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.info("No emergency requests available yet.")


    # ---------------------------------
    # 3. AI INTELLIGENCE
    # ---------------------------------

    with right:

        st.markdown("#### AI Intelligence")

        if emergency_requests:

            latest = max(
                emergency_requests,
                key=lambda item: item.get("id", 0)
            )

            predicted_urgency = latest.get(
                "predicted_urgency", "Not available"
            )

            confidence = latest.get("ml_confidence")

            if isinstance(confidence, (int, float)):
                confidence_display = f"{confidence * 100:.1f}%"
            else:
                confidence_display = "Not available"

            resources = latest.get(
                "resource_recommendations", {}
            ) or {}

            recommended_count = sum(
                1 for value in resources.values()
                if value is True
            ) if isinstance(resources, dict) else 0

            st.markdown(f"""
            <div class="status-panel">
                <p style="color:#91a8c1;">LATEST ML URGENCY PREDICTION</p>
                <h2 style="color:#35c8f2;">{predicted_urgency}</h2>
                <p style="color:#91a8c1;">Model Confidence: {confidence_display}</p>
                <hr>
                <p style="color:#91a8c1;">RESOURCE RECOMMENDATIONS</p>
                <h2 style="color:#35d69a;">{recommended_count}</h2>
                <p style="color:#91a8c1;">Resources recommended for latest case</p>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.info("AI intelligence results will appear when emergency requests are received.")

    st.markdown("---")

    # ---------------------------------
    # 4. LATEST CASE INTELLIGENCE
    # ---------------------------------

    st.markdown(
        '<div class="section-label">LATEST CASE INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    if emergency_requests:

        latest = max(
            emergency_requests,
            key=lambda item: item.get("id", 0)
        )

        nlp_data = latest.get("nlp_analysis", {}) or {}

        st.markdown(f"#### {latest.get('area', 'Unknown Area')}")

        info1, info2 = st.columns(2)
        with info1:

            st.markdown("**NLP DETECTED SIGNALS**")

            detected_signals = nlp_data.get(
                "detected_signals", []
            )

            if detected_signals:

                st.success(
                    f"{nlp_data.get('signal_count', len(detected_signals))} "
                    "emergency signals detected"
                )

                for signal in detected_signals:

                    category = signal.get(
                        "category", "Unknown"
                    )

                    evidence = signal.get(
                        "evidence", ""
                    )

                    st.markdown(
                        f"- **{category.replace('_', ' ').title()}**"
                    )

                    if evidence:
                        st.caption(f"Evidence: {evidence}")

            else:
                st.caption("No NLP signals available for this case.")



        with info2:

            st.markdown("**RECOMMENDED RESOURCES**")

            resources = latest.get(
                "resource_recommendations", {}
            ) or {}

            resource_names = {
                "blankets": "Blankets",
                "winter_clothing": "Winter Clothing",
                "temporary_shelter": "Temporary Shelter",
                "shelter_repair": "Shelter Repair",
                "heating_support": "Heating Support",
                "waterproofing_support": "Waterproofing Support"
            }

            if isinstance(resources, dict):

                recommended = [
                    resource_names.get(key, key.replace("_", " ").title())
                    for key, value in resources.items()
                    if value is True
                ]

                if recommended:
                    for resource in recommended:
                        st.markdown(f"- 🟢 {resource}")
                else:
                    st.caption("No resources recommended for this case.")

            else:
                st.caption("Resource information unavailable.")

    else:
        st.info("Latest case intelligence will appear here when data is available.")





# ---------------------------------
# OTHER PAGES — PLACEHOLDERS
# ---------------------------------


elif page == "Live Emergencies":

    st.title("Emergency Operations")
    st.caption("Monitor and investigate incoming winter emergency requests.")

    if not backend_connected:
        st.error("Backend connection unavailable.")

    elif not emergency_requests:
        st.info("No emergency requests found.")

    else:
        priority_options = ["All", "Critical", "High", "Medium", "Low"]

        selected_priority = st.selectbox(
            "Filter by priority",
            priority_options
        )

        filtered_requests = emergency_requests

        if selected_priority != "All":
            filtered_requests = [
                item for item in emergency_requests
                if item.get("priority", "").lower()
                == selected_priority.lower()
            ]

        st.markdown("### Emergency Requests")

        st.caption(
            f"Showing {len(filtered_requests)} of "
            f"{len(emergency_requests)} emergency requests"
        )

        if filtered_requests:

            table_data = []

            for item in filtered_requests:
                table_data.append({
                    "Request ID": item.get("id"),
                    "Area": item.get("area"),
                    "Household": item.get("household_size"),
                    "Temperature": (
                        f"{item.get('temperature')} °C"
                        if item.get("temperature") is not None
                        else "N/A"
                    ),
                    "Priority": item.get("priority"),
                    "ML Urgency": item.get("predicted_urgency"),
                    "ML Confidence": (
                        f"{item.get('ml_confidence'):.1%}"
                        if item.get("ml_confidence") is not None
                        else "N/A"
                    )
                })

            st.dataframe(
                table_data,
                use_container_width=True,
                hide_index=True
            )

            # CASE EXPLORER
            st.markdown("### Case Explorer")

            request_options = {
                f"#{item.get('id')} | {item.get('area')} | {item.get('priority')}": item
                for item in filtered_requests
            }

            selected_case = st.selectbox(
                "Select an emergency case",
                list(request_options.keys())
            )

            case = request_options[selected_case]

            st.markdown("---")
            st.markdown(f"#### Emergency #{case.get('id')}")

            left, right = st.columns(2)

            with left:
                st.markdown("**LOCATION & HOUSEHOLD**")
                st.write("Area:", case.get("area"))
                st.write("Household size:", case.get("household_size"))
                st.write("Elderly people:", case.get("elderly_count"))
                st.write("Children under 5:", case.get("children_under_5"))
                st.write("Temperature:", case.get("temperature"), "°C")

            with right:
                st.markdown("**RISK ASSESSMENT**")
                st.write("Priority:", case.get("priority"))
                st.write("Priority score:", case.get("priority_score"), "/100")
                st.write("ML predicted urgency:", case.get("predicted_urgency"))

                confidence = case.get("ml_confidence")

                if confidence is not None:
                    st.write("ML confidence:", f"{confidence:.1%}")

            # SHELTER INFORMATION
            st.markdown("---")
            st.markdown("### Shelter & Protection")

            col1, col2 = st.columns(2)

            with col1:
                st.write("Shelter condition:", case.get("shelter_condition"))

            with col2:
                st.write("Winter protection:", case.get("winter_protection"))

            # PRIORITY REASONS
            st.markdown("---")
            st.markdown("### Priority Reasoning")

            priority_reasons = case.get("priority_reasons", [])

            if priority_reasons:
                for reason in priority_reasons:
                    st.write(f"• {reason}")
            else:
                st.info("No priority reasoning available for this record.")

            # NLP INTELLIGENCE
            st.markdown("---")
            st.markdown("### NLP Intelligence")

            nlp_data = case.get("nlp_analysis", {}) or {}
            detected_signals = nlp_data.get("detected_signals", [])

            if detected_signals:

                st.success(
                    f"{nlp_data.get('signal_count', len(detected_signals))} "
                    "emergency signals detected"
                )

                for signal in detected_signals:
                    category = signal.get("category", "Unknown")
                    evidence = signal.get("evidence", "")

                    st.write(f"**{category.replace('_', ' ').title()}**")
                    st.caption(f"Evidence: {evidence}")

            else:
                st.info("No NLP analysis available for this record.")



            # RESOURCE RECOMMENDATIONS
            st.markdown("---")
            st.markdown("### ML Resource Recommendations")

            resource_data = case.get("resource_recommendations") or {}

            if resource_data:

                resource_labels = {
                    "blankets": "Blankets",
                    "winter_clothing": "Winter Clothing",
                    "temporary_shelter": "Temporary Shelter",
                    "shelter_repair": "Shelter Repair",
                    "heating_support": "Heating Support",
                    "waterproofing_support": "Waterproofing Support"
                }

                recommended = [
                    label
                    for key, label in resource_labels.items()
                    if resource_data.get(key, False)
                ]

                not_recommended = [
                    label
                    for key, label in resource_labels.items()
                    if not resource_data.get(key, False)
                ]

                if recommended:
                    st.success("Recommended resources")

                    for resource in recommended:
                        st.write(f"✓ {resource}")

                if not_recommended:
                    with st.expander("Other resources"):
                        for resource in not_recommended:
                            st.write(f"— {resource}")

            else:
                st.info("No resource recommendations available.")

            # EMERGENCY DESCRIPTION
            st.markdown("---")
            st.markdown("### Emergency Description")
            st.info(case.get("description") or "No description available.")

        else:
            st.warning("No requests match the selected priority.")



# ---------------------------------
# RESPONSE OPERATIONS
# ---------------------------------

elif page == "Response Operations":

    st.markdown("### RESPONSE OPERATIONS CENTRE")
    st.caption(
        "Coordinate emergency teams, allocate resources "
        "and track response progress."
    )

    if not backend_connected:
        st.error("Backend connection unavailable.")

    elif not emergency_requests:
        st.info("No emergency records available.")

    else:

        # 1. OPERATIONAL STATISTICS

        total_cases = len(emergency_requests)

        pending_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status", "Pending") == "Pending"
        )

        active_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") in [
                "Under Review", "In Progress"
            ]
        )

        resolved_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") == "Resolved"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("TOTAL CASES", total_cases)
        col2.metric("PENDING", pending_cases)
        col3.metric("ACTIVE RESPONSES", active_cases)
        col4.metric("RESOLVED", resolved_cases)


        st.markdown("---")

        # 2. UNASSIGNED EMERGENCY ALERTS

        st.markdown("### Unassigned Emergency Alerts")

        unassigned_cases = [
            item for item in emergency_requests
            if not (item.get("assigned_team") or "").strip()
            and item.get("response_status", "Pending") != "Resolved"
        ]

        high_priority_unassigned = [
            item for item in unassigned_cases
            if item.get("priority") in ["Critical", "High"]
        ]

        col1, col2 = st.columns(2)

        col1.metric(
            "UNASSIGNED EMERGENCIES",
            len(unassigned_cases)
        )

        col2.metric(
            "HIGH-RISK UNASSIGNED",
            len(high_priority_unassigned)
        )

        if unassigned_cases:

            st.warning(
                f"{len(unassigned_cases)} active emergencies "
                "do not have an assigned response team."
            )

            for item in unassigned_cases:

                with st.expander(
                    f"Emergency #{item.get('id')} | "
                    f"{item.get('area')} | "
                    f"{item.get('priority')}"
                ):

                    st.write(
                        "**Response Status:**",
                        item.get("response_status", "Pending")
                    )

                    st.write(
                        "**Priority Score:**",
                        f"{item.get('priority_score', 0)}/100"
                    )

                    st.write(
                        "**Household Size:**",
                        item.get("household_size", 0)
                    )

                    st.write(
                        "**ML Urgency:**",
                        item.get("predicted_urgency", "N/A")
                    )

                    st.info(
                        "Action required: Assign a response team "
                        "through the Emergency Case Selection section below."
                    )

        else:

            st.success(
                "All active emergencies have an assigned response team."
            )

        st.markdown("---")
        # 3. CASE SELECTION

        st.markdown("### Emergency Case Selection")

        request_options = {
            f"#{item.get('id')} | {item.get('area')} | "
            f"{item.get('priority')}": item
            for item in emergency_requests
        }

        selected_case_name = st.selectbox(
            "Select emergency to manage",
            list(request_options.keys())
        )

        case = request_options[selected_case_name]

        case_id = case.get("id")

        current_status = case.get(
            "response_status", "Pending"
        )

        st.markdown("---")

        # 4. RESPONSE MANAGEMENT FORM

        st.markdown("### Manage Emergency Response")

        status_options = [
            "Pending",
            "Under Review",
            "In Progress",
            "Resolved"
        ]

        current_team = case.get("assigned_team") or ""

        current_resources = (
            case.get("allocated_resources") or {}
        )

        resource_labels = {
            "blankets": "Blankets",
            "winter_clothing": "Winter Clothing",
            "temporary_shelter": "Temporary Shelter",
            "shelter_repair": "Shelter Repair",
            "heating_support": "Heating Support",
            "waterproofing_support": "Waterproofing Support"
        }

        with st.form("response_management_form"):

            selected_status = st.selectbox(
                "Response Status",
                status_options,
                index=status_options.index(current_status)
                if current_status in status_options else 0
            )

            assigned_team = st.text_input(
                "Assign Response Team",
                value=current_team,
                placeholder="Enter response team name"
            )

            st.markdown("#### Allocate Resources")

            st.caption(
                "Enter actual allocated quantities. "
                "These are separate from ML recommendations."
            )

            resource_col1, resource_col2 = st.columns(2)

            allocated_resources = {}

            for index, (key, label) in enumerate(
                resource_labels.items()
            ):

                target_col = (
                    resource_col1 if index % 2 == 0
                    else resource_col2
                )

                with target_col:

                    allocated_resources[key] = st.number_input(
                        label,
                        min_value=0,
                        max_value=10000,
                        value=int(current_resources.get(key, 0)),
                        step=1,
                        key=f"resource_{case_id}_{key}"
                    )

            response_notes = st.text_area(
                "Response Notes",
                value=case.get("response_notes") or "",
                placeholder="Enter response updates and operational notes..."
            )

            submit_response = st.form_submit_button(
                "UPDATE EMERGENCY RESPONSE",
                use_container_width=True
            )

        # 5. SAVE RESPONSE TO BACKEND

        if submit_response:

            payload = {
                "response_status": selected_status,
                "assigned_team": assigned_team.strip() or None,
                "allocated_resources": allocated_resources,
                "response_notes": response_notes.strip() or None
            }

            try:

                update_response = requests.patch(
                    f"{API_URL}/requests/{case_id}/response",
                    json=payload,
                    timeout=10
                )

                update_response.raise_for_status()

                st.success(
                    f"Emergency #{case_id} response updated successfully."
                )

                st.rerun()

            except requests.exceptions.RequestException as error:

                st.error(
                    f"Unable to update emergency response: {error}"
                )



        # ---------------------------------
        # 6. RESPONSE PERFORMANCE INTELLIGENCE
        # ---------------------------------

        st.markdown("---")
        st.markdown("### Response Performance Intelligence")

        st.caption(
            "Monitor response distribution, team workload "
            "and resource deployment across emergency cases."
        )

        # 1. RESPONSE STATUS DISTRIBUTION

        status_counts = {
            "Pending": 0,
            "Under Review": 0,
            "In Progress": 0,
            "Resolved": 0
        }

        for item in emergency_requests:

            status = item.get("response_status", "Pending")

            if status in status_counts:
                status_counts[status] += 1

        status_df = pd.DataFrame({
            "Response Status": list(status_counts.keys()),
            "Cases": list(status_counts.values())
        })

        st.markdown("#### Response Status Distribution")

        st.bar_chart(
            status_df.set_index("Response Status")
        )

        # 2. TEAM-WISE WORKLOAD

        team_workload = {}

        for item in emergency_requests:

            team = (
                item.get("assigned_team") or "Unassigned"
            ).strip()

            team_workload[team] = (
                team_workload.get(team, 0) + 1
            )

        st.markdown("#### Response Team Workload")

        if team_workload:

            team_df = pd.DataFrame({
                "Response Team": list(team_workload.keys()),
                "Assigned Cases": list(team_workload.values())
            })

            st.bar_chart(
                team_df.set_index("Response Team")
            )

            st.dataframe(
                team_df.sort_values(
                    by="Assigned Cases",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No response team assignments available.")

        # 3. TEAM-WISE RESOURCE DEPLOYMENT

        st.markdown("#### Team-wise Resource Deployment")

        team_resources = {}

        for item in emergency_requests:

            team = (
                item.get("assigned_team") or "Unassigned"
            ).strip()

            allocations = (
                item.get("allocated_resources") or {}
            )

            if not isinstance(allocations, dict):
                continue

            if team not in team_resources:
                team_resources[team] = 0

            for quantity in allocations.values():

                try:
                    team_resources[team] += int(quantity or 0)
                except (TypeError, ValueError):
                    continue

        if any(team_resources.values()):

            deployment_df = pd.DataFrame({
                "Response Team": list(team_resources.keys()),
                "Allocated Units": list(team_resources.values())
            })

            deployment_df = deployment_df[
                deployment_df["Allocated Units"] > 0
            ]

            st.bar_chart(
                deployment_df.set_index("Response Team")
            )

            st.dataframe(
                deployment_df.sort_values(
                    by="Allocated Units",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No resource allocations have been recorded yet.")

        # 4. OPERATIONAL PERFORMANCE SUMMARY

        st.markdown("#### Operational Performance Summary")

        total_cases = len(emergency_requests)

        assigned_cases = sum(
            1 for item in emergency_requests
            if (item.get("assigned_team") or "").strip()
        )

        active_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") in [
                "Under Review", "In Progress"
            ]
        )

        resolved_cases = sum(
            1 for item in emergency_requests
            if item.get("response_status") == "Resolved"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "TEAM ASSIGNMENT RATE",
            f"{(assigned_cases / total_cases * 100):.1f}%"
            if total_cases else "0%"
        )

        col2.metric(
            "ACTIVE CASES",
            active_cases
        )

        col3.metric(
            "RESOLVED CASES",
            resolved_cases
        )

        col4.metric(
            "UNASSIGNED CASES",
            total_cases - assigned_cases
        )

        # 5. OPERATIONAL INSIGHTS

        st.markdown("#### Operational Insights")

        if total_cases:

            if resolved_cases == total_cases:

                st.success(
                    "All recorded emergencies have been resolved."
                )

            elif resolved_cases > 0:

                st.info(
                    f"{resolved_cases} out of {total_cases} "
                    "emergencies have been resolved."
                )

            if total_cases - assigned_cases > 0:

                st.warning(
                    f"{total_cases - assigned_cases} emergencies "
                    "still need response team assignment."
                )

            if active_cases > 0:

                st.info(
                    f"{active_cases} emergencies are currently "
                    "under review or in progress."
                )

            if resolved_cases == 0:

                st.caption(
                    "No resolved cases are available yet. "
                    "Resolution performance will become meaningful "
                    "as teams close emergency cases."
                )



        # ---------------------------------
        # 7. EMERGENCY RESPONSE EFFECTIVENESS
        # ---------------------------------

        st.markdown("---")
        st.markdown("### Emergency Response Effectiveness")

        st.caption(
            "Evaluate emergency resolution speed, "
            "priority-wise outcomes and team performance."
        )

        # 1. COLLECT RESOLVED EMERGENCY RECORDS

        resolved_records = []

        for item in emergency_requests:

            if item.get("response_status") != "Resolved":
                continue

            created_at = item.get("created_at")
            resolved_at = item.get("resolved_at")

            if not created_at or not resolved_at:
                continue

            try:
                created_time = pd.to_datetime(
                    created_at, utc=True
                )

                resolved_time = pd.to_datetime(
                    resolved_at, utc=True
                )

                duration_hours = (
                    resolved_time - created_time
                ).total_seconds() / 3600

                if duration_hours < 0:
                    continue

                resolved_records.append({
                    "Emergency ID": item.get("id"),
                    "Area": item.get("area"),
                    "Priority": item.get("priority", "Unknown"),
                    "Response Team": (
                        item.get("assigned_team") or "Unassigned"
                    ),
                    "Resolution Time (Hours)": round(
                        duration_hours, 2
                    )
                })

            except (TypeError, ValueError):
                continue

        # 2. OVERALL RESOLUTION METRICS

        total_cases = len(emergency_requests)

        resolved_count = sum(
            1 for item in emergency_requests
            if item.get("response_status") == "Resolved"
        )

        resolution_rate = (
            resolved_count / total_cases * 100
            if total_cases else 0
        )

        if resolved_records:

            average_resolution_hours = sum(
                item["Resolution Time (Hours)"]
                for item in resolved_records
            ) / len(resolved_records)

            st.markdown("#### Resolution Performance")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "RESOLVED EMERGENCIES",
                resolved_count
            )

            col2.metric(
                "OVERALL RESOLUTION RATE",
                f"{resolution_rate:.1f}%"
            )

            col3.metric(
                "AVERAGE RESOLUTION TIME",
                f"{average_resolution_hours:.1f} hrs"
            )

            st.dataframe(
                pd.DataFrame(resolved_records),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.markdown("#### Resolution Performance")

            col1, col2 = st.columns(2)

            col1.metric(
                "RESOLVED EMERGENCIES",
                resolved_count
            )

            col2.metric(
                "OVERALL RESOLUTION RATE",
                f"{resolution_rate:.1f}%"
            )

            st.info(
                "Resolution-time analysis will appear "
                "after the first emergency is successfully resolved."
            )

        # 3. PRIORITY-WISE RESOLUTION RATE

        st.markdown("#### Priority-wise Resolution Performance")

        priority_summary = []

        for priority in ["Critical", "High", "Medium", "Low"]:

            priority_cases = [
                item for item in emergency_requests
                if item.get("priority") == priority
            ]

            priority_resolved = sum(
                1 for item in priority_cases
                if item.get("response_status") == "Resolved"
            )

            case_count = len(priority_cases)

            priority_summary.append({
                "Priority": priority,
                "Total Cases": case_count,
                "Resolved Cases": priority_resolved,
                "Resolution Rate (%)": round(
                    priority_resolved / case_count * 100, 1
                ) if case_count else 0
            })

        priority_df = pd.DataFrame(priority_summary)

        if priority_df["Total Cases"].sum() > 0:

            st.bar_chart(
                priority_df.set_index("Priority")[
                    ["Total Cases", "Resolved Cases"]
                ]
            )

            st.dataframe(
                priority_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No priority-wise records available.")

        # 4. TEAM-WISE RESOLUTION PERFORMANCE

        st.markdown("#### Response Team Effectiveness")

        team_summary = {}

        for item in emergency_requests:

            team = (
                item.get("assigned_team") or "Unassigned"
            ).strip()

            if team == "Unassigned":
                continue

            if team not in team_summary:
                team_summary[team] = {
                    "Assigned Cases": 0,
                    "Resolved Cases": 0
                }

            team_summary[team]["Assigned Cases"] += 1

            if item.get("response_status") == "Resolved":
                team_summary[team]["Resolved Cases"] += 1

        if team_summary:

            team_performance = []

            for team, stats in team_summary.items():

                assigned = stats["Assigned Cases"]
                resolved = stats["Resolved Cases"]

                team_performance.append({
                    "Response Team": team,
                    "Assigned Cases": assigned,
                    "Resolved Cases": resolved,
                    "Resolution Rate (%)": round(
                        resolved / assigned * 100, 1
                    ) if assigned else 0
                })

            team_df = pd.DataFrame(team_performance)

            st.bar_chart(
                team_df.set_index("Response Team")[
                    ["Assigned Cases", "Resolved Cases"]
                ]
            )

            st.dataframe(
                team_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "Team effectiveness will appear "
                "after response teams are assigned."
            )

        # 5. RESPONSE EFFECTIVENESS INSIGHTS

        st.markdown("#### Effectiveness Insights")

        if resolved_count == 0:

            st.warning(
                "No emergencies have been resolved yet. "
                "Continue tracking response operations to "
                "build meaningful performance data."
            )

        else:

            st.success(
                f"{resolved_count} out of {total_cases} "
                f"emergencies have been resolved "
                f"({resolution_rate:.1f}%)."
            )

            if resolved_records:

                st.info(
                    f"Average recorded resolution time: "
                    f"{average_resolution_hours:.1f} hours."
                )



        # ---------------------------------
        # 8. EMERGENCY RESPONSE PRIORITISATION
        # ---------------------------------

        st.markdown("---")
        st.markdown("### Emergency Response Prioritisation")

        st.caption(
            "Identify overdue emergencies, monitor critical cases "
            "and recommend response escalation."
        )

        # 1. RESPONSE SLA TARGETS
        # Starter operational targets in hours.
        # These are configurable demo targets, not official standards.

        sla_targets = {
            "Critical": 1,
            "High": 3,
            "Medium": 6,
            "Low": 12
        }

        st.markdown("#### Response SLA Configuration")

        sla_df = pd.DataFrame({
            "Priority": list(sla_targets.keys()),
            "Target Response Time (Hours)": list(
                sla_targets.values()
            )
        })

        st.dataframe(
            sla_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "These initial SLA targets are illustrative. "
            "Adjust them according to your organisation's "
            "actual emergency response policy."
        )

        # 2. ANALYSE ACTIVE EMERGENCIES

        from datetime import datetime, timezone

        active_emergencies = []
        overdue_emergencies = []
        critical_watchlist = []

        current_time = datetime.now(timezone.utc)

        for item in emergency_requests:

            status = item.get("response_status", "Pending")
            priority = item.get("priority", "Low")

            if status == "Resolved":
                continue

            if status not in [
                "Pending", "Under Review", "In Progress"
            ]:
                continue

            created_at = item.get("created_at")

            if not created_at:
                continue

            try:
                created_time = pd.to_datetime(
                    created_at,
                    utc=True
                ).to_pydatetime()

                elapsed_hours = (
                    current_time - created_time
                ).total_seconds() / 3600

                if elapsed_hours < 0:
                    continue

            except (TypeError, ValueError):
                continue

            target_hours = sla_targets.get(priority, 12)

            is_overdue = elapsed_hours > target_hours

            team = (
                item.get("assigned_team") or "Unassigned"
            ).strip()

            record = {
                "Emergency ID": item.get("id"),
                "Area": item.get("area"),
                "Priority": priority,
                "Response Status": status,
                "Response Team": team,
                "Elapsed Hours": round(elapsed_hours, 2),
                "SLA Target (Hours)": target_hours,
                "SLA Status": (
                    "OVERDUE" if is_overdue else "Within Target"
                )
            }

            active_emergencies.append(record)

            if is_overdue:
                overdue_emergencies.append(record)

            if priority in ["Critical", "High"]:
                critical_watchlist.append(record)

        # 3. SLA OVERVIEW

        st.markdown("#### SLA Monitoring Overview")

        total_active = len(active_emergencies)
        total_overdue = len(overdue_emergencies)
        within_target = total_active - total_overdue

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "ACTIVE EMERGENCIES",
            total_active
        )

        col2.metric(
            "OVERDUE EMERGENCIES",
            total_overdue
        )

        col3.metric(
            "WITHIN SLA TARGET",
            within_target
        )

        if total_overdue > 0:

            st.warning(
                f"{total_overdue} active emergencies "
                "have exceeded their configured response targets."
            )

        elif total_active > 0:

            st.success(
                "All active emergencies are currently "
                "within their configured response targets."
            )

        else:

            st.info(
                "No active emergencies are available for SLA monitoring."
            )

        # 4. OVERDUE RESPONSE ALERTS

        st.markdown("#### Overdue Response Alerts")

        if overdue_emergencies:

            overdue_df = pd.DataFrame(overdue_emergencies)

            st.dataframe(
                overdue_df.sort_values(
                    by="Elapsed Hours",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "No overdue emergency responses detected."
            )

        # 5. CRITICAL CASE WATCHLIST

        st.markdown("#### Critical Case Watchlist")

        if critical_watchlist:

            watchlist_df = pd.DataFrame(critical_watchlist)

            st.dataframe(
                watchlist_df.sort_values(
                    by="Priority",
                    ascending=True
                ),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No active Critical or High priority cases."
            )

        # 6. ESCALATION RECOMMENDATIONS

        st.markdown("#### Recommended Escalation Actions")

        escalation_count = 0

        escalation_cases = sorted(
            active_emergencies,
            key=lambda x: (
                0 if x["Priority"] == "Critical" else
                1 if x["Priority"] == "High" else
                2 if x["Priority"] == "Medium" else 3,
                -x["Elapsed Hours"]
            )
        )

        for item in escalation_cases:

            priority = item["Priority"]
            status = item["Response Status"]
            team = item["Response Team"]
            overdue = item["SLA Status"] == "OVERDUE"

            if priority == "Critical":

                recommendation = (
                    "Immediate attention: prioritise this "
                    "emergency and verify response team action."
                )

            elif overdue:

                recommendation = (
                    "Escalate: response target exceeded. "
                    "Review team assignment and response progress."
                )

            elif team == "Unassigned":

                recommendation = (
                    "Assign a response team as soon as possible."
                )

            elif status == "Pending":

                recommendation = (
                    "Review the case and initiate response operations."
                )

            else:

                recommendation = (
                    "Continue monitoring response progress."
                )

            if (
                priority == "Critical"
                or overdue
                or team == "Unassigned"
                or status == "Pending"
            ):

                escalation_count += 1

                with st.expander(
                    f"Emergency #{item['Emergency ID']} | "
                    f"{item['Area']} | {priority}"
                ):

                    st.write(
                        "**Response Status:**",
                        status
                    )

                    st.write(
                        "**Assigned Team:**",
                        team
                    )

                    st.write(
                        "**Elapsed Time:**",
                        f"{item['Elapsed Hours']} hours"
                    )

                    st.write(
                        "**SLA Status:**",
                        item["SLA Status"]
                    )

                    st.warning(recommendation)

        if escalation_count == 0:

            st.success(
                "No additional escalation actions are currently indicated."
            )

        st.caption(
            "Escalation recommendations are rule-based operational "
            "suggestions. They do not automatically dispatch teams "
            "or contact emergency services."
        )




elif page == "Emergency Map":

    st.title("Emergency Intelligence Map")
    st.caption("Geospatial monitoring of winter emergency locations.")

    if not backend_connected:
        st.error("Backend connection unavailable.")

    elif not emergency_requests:
        st.info("No emergency locations available.")

    else:

        import pydeck as pdk
        import pandas as pd

        # ---------------------------------
        # PREPARE MAP DATA
        # ---------------------------------

        map_data = []

        for item in emergency_requests:

            latitude = item.get("latitude")
            longitude = item.get("longitude")

            if latitude is None or longitude is None:
                continue

            priority = str(
                item.get("priority", "Low")
            ).upper()

            if priority == "CRITICAL":
                color = [255, 65, 65]

            elif priority == "HIGH":
                color = [255, 165, 50]

            elif priority == "MEDIUM":
                color = [53, 200, 242]

            else:
                color = [53, 214, 154]

            elderly = item.get("elderly_count") or 0
            children = item.get("children_under_5") or 0

            map_data.append({
                "latitude": latitude,
                "longitude": longitude,
                "area": item.get("area", "Unknown"),
                "priority": priority,
                "request_id": item.get("id"),
                "priority_score": item.get("priority_score", 0),
                "household_size": item.get("household_size", 0),
                "elderly_count": elderly,
                "children_under_5": children,
                "vulnerable_people": elderly + children,
                "temperature": item.get("temperature", "N/A"),
                "color": color
            })

        if not map_data:

            st.warning("No valid coordinates available.")

        else:

            # ---------------------------------
            # MAP INTELLIGENCE SUMMARY
            # ---------------------------------

            critical_count = sum(
                1 for item in map_data
                if item["priority"] == "CRITICAL"
            )

            high_count = sum(
                1 for item in map_data
                if item["priority"] == "HIGH"
            )

            vulnerable_count = sum(
                item["vulnerable_people"]
                for item in map_data
            )

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "MAPPED EMERGENCIES",
                    len(map_data)
                )

            with col2:
                st.metric(
                    "CRITICAL CASES",
                    critical_count
                )

            with col3:
                st.metric(
                    "HIGH PRIORITY",
                    high_count
                )

            with col4:
                st.metric(
                    "VULNERABLE PEOPLE",
                    vulnerable_count
                )

            st.markdown("---")

            # ---------------------------------
            # MAP LEGEND
            # ---------------------------------

            st.markdown("### Emergency Location Map")

            st.markdown(
                "🔴 Critical &nbsp;&nbsp; "
                "🟠 High &nbsp;&nbsp; "
                "🔵 Medium &nbsp;&nbsp; "
                "🟢 Low",
                unsafe_allow_html=True
            )

            # ---------------------------------
            # CREATE INTERACTIVE MAP
            # ---------------------------------

            map_df = pd.DataFrame(map_data)

            view_state = pdk.ViewState(
                latitude=map_df["latitude"].mean(),
                longitude=map_df["longitude"].mean(),
                zoom=7,
                pitch=35
            )

            scatter_layer = pdk.Layer(
                "ScatterplotLayer",
                data=map_df,
                get_position="[longitude, latitude]",
                get_fill_color="color",
                get_line_color=[255, 255, 255],
                get_radius=1800,
                radius_min_pixels=8,
                radius_max_pixels=24,
                pickable=True,
                auto_highlight=True
            )

            tooltip = {
                "html": """
                <div style="color:#ffffff;">
                    <b>Emergency #{request_id}</b><br/>
                    Area: {area}<br/>
                    Priority: {priority}<br/>
                    Priority Score: {priority_score}/100<br/>
                    Household: {household_size}<br/>
                    Elderly: {elderly_count}<br/>
                    Children under 5: {children_under_5}<br/>
                    Vulnerable People: {vulnerable_people}<br/>
                    Temperature: {temperature} °C
                </div>
                """,
                "style": {
                    "backgroundColor": "#101827",
                    "color": "white",
                    "padding": "12px",
                    "borderRadius": "8px"
                }
            }

            deck = pdk.Deck(
                layers=[scatter_layer],
                initial_view_state=view_state,
                tooltip=tooltip,
                map_style="dark"
            )

            st.pydeck_chart(
                deck,
                use_container_width=True
            )

            # ---------------------------------
            # MAPPED EMERGENCY LOCATIONS
            # ---------------------------------

            st.markdown("---")
            st.markdown("### Mapped Emergency Locations")

            for item in map_data:

                with st.container(border=True):

                    st.markdown(
                        f"**Emergency #{item['request_id']} — "
                        f"{item['area']}**"
                    )

                    st.write(
                        f"Priority: {item['priority']} | "
                        f"Score: {item['priority_score']}/100"
                    )

                    st.write(
                        f"Household: {item['household_size']} | "
                        f"Elderly: {item['elderly_count']} | "
                        f"Children under 5: {item['children_under_5']}"
                    )

                    st.write(
                        f"Temperature: {item['temperature']} °C"
                    )

                    st.caption(
                        f"Coordinates: {item['latitude']}, "
                        f"{item['longitude']}"
                    )


elif page == "Resource Intelligence":

    st.markdown("## Resource Intelligence")
    st.markdown(
        "AI-powered resource demand analysis across reported winter emergencies."
    )

    st.markdown("---")

    if not backend_connected:
        st.error("Backend connection unavailable. Please start the FastAPI server.")

    elif not emergency_requests:
        st.info("No emergency requests available for resource analysis.")

    else:
        # Resource names and display labels
        resource_labels = {
            "blankets": "Blankets",
            "winter_clothing": "Winter Clothing",
            "temporary_shelter": "Temporary Shelter",
            "shelter_repair": "Shelter Repair",
            "heating_support": "Heating Support",
            "waterproofing_support": "Waterproofing Support"
        }

        # Count resource recommendations
        resource_counts = {
            label: 0 for label in resource_labels.values()
        }

        analysed_cases = []

        for item in emergency_requests:
            resources = item.get("resource_recommendations") or {}

            # Skip cases without resource analysis
            if not resources:
                continue

            analysed_cases.append(item)

            for key, label in resource_labels.items():
                if resources.get(key) is True:
                    resource_counts[label] += 1

        total_analysed = len(analysed_cases)
        total_recommendations = sum(resource_counts.values())

        # Find most requested resource
        if total_recommendations > 0:
            most_requested = max(
                resource_counts,
                key=resource_counts.get
            )
        else:
            most_requested = "None"

        # Summary metrics
        st.markdown("### Resource Demand Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Analysed Cases",
                total_analysed
            )

        with col2:
            st.metric(
                "Total Resource Recommendations",
                total_recommendations
            )

        with col3:
            st.metric(
                "Most Requested Resource",
                most_requested
            )

        st.caption(
            f"Resource analysis available for {total_analysed} "
            f"out of {len(emergency_requests)} emergency cases."
        )

        st.markdown("---")

        # Aggregate resource demand
        st.markdown("### Aggregate Resource Demand")

        import pandas as pd

        resource_df = pd.DataFrame({
            "Resource": list(resource_counts.keys()),
            "Cases Requiring Resource": list(resource_counts.values())
        })

        st.bar_chart(
            resource_df.set_index("Resource"),
            horizontal=True
        )

        st.dataframe(
            resource_df.sort_values(
                by="Cases Requiring Resource",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # Case-wise resource breakdown
        st.markdown("### Case-wise Resource Requirements")

        if not analysed_cases:
            st.info(
                "Resource recommendations have not been generated "
                "for any emergency cases yet."
            )

        else:
            for item in analysed_cases:

                resources = item.get("resource_recommendations") or {}

                required_resources = [
                    label
                    for key, label in resource_labels.items()
                    if resources.get(key) is True
                ]

                with st.expander(
                    f"Case #{item.get('id')} | "
                    f"{item.get('area', 'Unknown Area')} | "
                    f"{item.get('priority', 'Unknown Priority')}"
                ):

                    st.markdown("**Location:** " + str(
                        item.get("area", "Unknown")
                    ))

                    st.markdown("**Priority:** " + str(
                        item.get("priority", "Unknown")
                    ))

                    st.markdown("**Recommended Resources:**")

                    if required_resources:
                        for resource in required_resources:
                            st.markdown(f"- {resource}")
                    else:
                        st.info(
                            "No resources were recommended for this case."
                        )


        # ---------------------------------
        # RESOURCE GAP ANALYSIS
        # ---------------------------------

        st.markdown("---")
        st.markdown("### Resource Allocation Gap Analysis")

        st.caption(
            "Compare AI-recommended resources with actual "
            "resource allocations recorded by response teams."
        )

        gap_summary = []

        gap_cases = []

        for key, label in resource_labels.items():

            recommended_cases = 0
            allocated_cases = 0
            unallocated_cases = 0
            total_allocated = 0

            for item in emergency_requests:

                recommendations = (
                    item.get("resource_recommendations") or {}
                )

                allocations = (
                    item.get("allocated_resources") or {}
                )

                if not isinstance(allocations, dict):
                    allocations = {}

                recommended = recommendations.get(key) is True

                try:
                    allocated_quantity = float(
                        allocations.get(key, 0) or 0
                    )
                except (TypeError, ValueError):
                    allocated_quantity = 0

                if recommended:
                    recommended_cases += 1

                    if allocated_quantity > 0:
                        allocated_cases += 1
                    else:
                        unallocated_cases += 1

                        gap_cases.append({
                            "Emergency ID": item.get("id"),
                            "Area": item.get("area"),
                            "Priority": item.get("priority"),
                            "Resource": label,
                            "Allocation Status": "Not allocated"
                        })

                if allocated_quantity > 0:
                    total_allocated += allocated_quantity

            gap_summary.append({
                "Resource": label,
                "Cases Recommended": recommended_cases,
                "Cases With Allocation": allocated_cases,
                "Unallocated Cases": unallocated_cases,
                "Total Units Allocated": total_allocated
            })

        gap_df = pd.DataFrame(gap_summary)

        # Allocation overview

        total_gaps = sum(
            row["Unallocated Cases"]
            for row in gap_summary
        )

        total_allocated_units = sum(
            row["Total Units Allocated"]
            for row in gap_summary
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Unallocated Recommendations",
            total_gaps
        )

        col2.metric(
            "Resources With Allocation",
            sum(
                row["Cases With Allocation"] > 0
                for row in gap_summary
            )
        )

        col3.metric(
            "Total Units Allocated",
            int(total_allocated_units)
        )

        st.markdown("#### Resource Allocation Overview")

        st.dataframe(
            gap_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("#### Unallocated Resource Alerts")

        if gap_cases:

            st.warning(
                f"{len(gap_cases)} recommended resource "
                "allocations have not yet been recorded."
            )

            st.dataframe(
                pd.DataFrame(gap_cases),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "All currently recommended resources have "
                "at least one recorded allocation."
            )

        st.caption(
            "Note: A recorded allocation does not prove that "
            "the quantity is sufficient. The current ML model "
            "recommends resource categories, not quantities."
        )



elif page == "Analytics":

    st.markdown("## Emergency Decision Intelligence")
    st.markdown(
        "Analyse emergency patterns, identify vulnerable communities "
        "and support smarter winter emergency response."
    )

    st.markdown("---")

    if not backend_connected:
        st.error("Backend connection unavailable.")

    elif not emergency_requests:
        st.info("No emergency data available for analytics.")

    else:
        import pandas as pd

        # ---------------------------------
        # DATA PREPARATION
        # ---------------------------------

        df = pd.DataFrame(emergency_requests).copy()

        expected_defaults = {
            "priority": "Unknown",
            "area": "Unknown",
            "priority_score": 0,
            "elderly_count": 0,
            "children_under_5": 0,
            "household_size": 0,
            "temperature": None
        }

        for column, default in expected_defaults.items():
            if column not in df.columns:
                df[column] = default

        df["priority"] = (
            df["priority"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .str.title()
        )

        df["area"] = (
            df["area"]
            .fillna("Unknown")
            .astype(str)
        )

        numeric_columns = [
            "priority_score",
            "elderly_count",
            "children_under_5",
            "household_size",
            "temperature"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

        df[numeric_columns] = df[numeric_columns].fillna(0)

        df["Vulnerable People"] = (
            df["elderly_count"] + df["children_under_5"]
        )

        # ---------------------------------
        # EMERGENCY OVERVIEW
        # ---------------------------------

        st.markdown("### Emergency Overview")

        total_cases = len(df)

        critical_cases = len(
            df[df["priority"] == "Critical"]
        )

        high_cases = len(
            df[df["priority"] == "High"]
        )

        unique_areas = df["area"].nunique()

        total_vulnerable = int(
            df["Vulnerable People"].sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Emergencies", total_cases)

        with col2:
            st.metric("Critical Cases", critical_cases)

        with col3:
            st.metric("High Priority", high_cases)

        with col4:
            st.metric("Vulnerable People", total_vulnerable)

        st.caption(
            f"Emergency coverage across {unique_areas} affected areas."
        )

        st.markdown("---")

        # ---------------------------------
        # PRIORITY DISTRIBUTION
        # ---------------------------------

        st.markdown("### Emergency Priority Distribution")

        priority_order = [
            "Critical",
            "High",
            "Medium",
            "Low"
        ]

        priority_counts = (
            df["priority"]
            .value_counts()
            .reindex(priority_order, fill_value=0)
        )

        priority_df = pd.DataFrame({
            "Priority": priority_counts.index,
            "Cases": priority_counts.values
        })

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Priority Breakdown")

            st.bar_chart(
                priority_df.set_index("Priority"),
                horizontal=True
            )

        with col2:
            st.markdown("#### Priority Statistics")

            st.dataframe(
                priority_df,
                use_container_width=True,
                hide_index=True
            )

        st.markdown("---")

        # ---------------------------------
        # AREA RISK INTELLIGENCE
        # ---------------------------------

        st.markdown("### Area Risk Intelligence")

        area_risk = (
            df.groupby("area")
            .agg(
                Emergency_Cases=("id", "count")
                if "id" in df.columns
                else ("priority_score", "count"),
                Average_Risk_Score=("priority_score", "mean"),
                Maximum_Risk_Score=("priority_score", "max")
            )
            .reset_index()
        )

        area_risk["Average_Risk_Score"] = (
            area_risk["Average_Risk_Score"].round(1)
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Average Risk Score by Area")

            st.bar_chart(
                area_risk.set_index("area")[
                    ["Average_Risk_Score"]
                ],
                horizontal=True
            )

        with col2:
            st.markdown("#### Maximum Risk Score by Area")

            st.bar_chart(
                area_risk.set_index("area")[
                    ["Maximum_Risk_Score"]
                ],
                horizontal=True
            )

        st.markdown("#### Area Risk Report")

        st.dataframe(
            area_risk.rename(columns={
                "area": "Area",
                "Emergency_Cases": "Emergency Cases",
                "Average_Risk_Score": "Average Score",
                "Maximum_Risk_Score": "Maximum Score"
            }),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # ---------------------------------
        # VULNERABILITY INTELLIGENCE
        # ---------------------------------

        st.markdown("### Vulnerability Intelligence")

        vulnerability_df = (
            df.groupby("area")
            .agg(
                Elderly_People=("elderly_count", "sum"),
                Children_Under_5=("children_under_5", "sum"),
                Vulnerable_People=("Vulnerable People", "sum")
            )
            .reset_index()
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Vulnerable Population by Area")

            st.bar_chart(
                vulnerability_df.set_index("area")[
                    ["Elderly_People", "Children_Under_5"]
                ],
                horizontal=True
            )

        with col2:
            st.markdown("#### Vulnerability Report")

            st.dataframe(
                vulnerability_df.rename(columns={
                    "area": "Area",
                    "Elderly_People": "Elderly",
                    "Children_Under_5": "Children Under 5",
                    "Vulnerable_People": "Total Vulnerable"
                }),
                use_container_width=True,
                hide_index=True
            )

        st.markdown("---")

        # ---------------------------------
        # RESOURCE DEMAND INTELLIGENCE
        # ---------------------------------

        st.markdown("### Resource Demand Intelligence")

        resource_labels = {
            "blankets": "Blankets",
            "winter_clothing": "Winter Clothing",
            "temporary_shelter": "Temporary Shelter",
            "shelter_repair": "Shelter Repair",
            "heating_support": "Heating Support",
            "waterproofing_support": "Waterproofing Support"
        }

        resource_counts = {
            label: 0 for label in resource_labels.values()
        }

        analysed_cases = 0

        for item in emergency_requests:

            resources = item.get(
                "resource_recommendations"
            ) or {}

            if not isinstance(resources, dict) or not resources:
                continue

            analysed_cases += 1

            for key, label in resource_labels.items():

                if resources.get(key) is True:
                    resource_counts[label] += 1

        resource_df = pd.DataFrame({
            "Resource": list(resource_counts.keys()),
            "Cases Requiring Resource": list(resource_counts.values())
        })

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Resource Demand Chart")

            st.bar_chart(
                resource_df.set_index("Resource"),
                horizontal=True
            )

        with col2:
            st.markdown("#### Resource Demand Report")

            st.dataframe(
                resource_df.sort_values(
                    "Cases Requiring Resource",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

        st.caption(
            f"Resource recommendations available for "
            f"{analysed_cases} out of {total_cases} cases."
        )

        st.markdown("---")

        # ---------------------------------
        # OPERATIONAL INSIGHTS
        # ---------------------------------

        st.markdown("### Operational Intelligence")

        highest_risk_score = df["priority_score"].max()

        highest_risk_areas = df.loc[
            df["priority_score"] == highest_risk_score,
            "area"
        ].unique().tolist()

        most_demanded_resource = resource_df.loc[
            resource_df["Cases Requiring Resource"].idxmax(),
            "Resource"
        ]

        highest_resource_demand = resource_df[
            "Cases Requiring Resource"
        ].max()

        insight_col1, insight_col2 = st.columns(2)

        with insight_col1:

            st.markdown("#### Highest Risk Location")

            st.metric(
                "Maximum Priority Score",
                f"{highest_risk_score:.0f}/100"
            )

            st.warning(
                "Highest-scoring area(s): "
                + ", ".join(highest_risk_areas)
            )

        with insight_col2:

            st.markdown("#### Highest Resource Demand")

            if highest_resource_demand > 0:

                st.metric(
                    "Most Requested Resource",
                    most_demanded_resource
                )

                st.caption(
                    f"Recommended for {highest_resource_demand} cases."
                )

            else:
                st.info("No resource recommendations available yet.")

        st.markdown("---")

        # ---------------------------------
        # EMERGENCY REPORT TIMELINE
        # ---------------------------------

        st.markdown("### Emergency Reports Over Time")

        if "created_at" in df.columns:

            df["created_at"] = pd.to_datetime(
                df["created_at"],
                errors="coerce",
                utc=True
            )

            timeline_df = df.dropna(
                subset=["created_at"]
            ).copy()

            if not timeline_df.empty:

                timeline_df["Report Date"] = (
                    timeline_df["created_at"]
                    .dt.strftime("%Y-%m-%d")
                )

                daily_counts = (
                    timeline_df
                    .groupby("Report Date")
                    .size()
                    .reset_index(name="Emergency Cases")
                )

                st.line_chart(
                    daily_counts.set_index("Report Date")
                )

            else:
                st.info(
                    "Valid report timestamps are not available yet."
                )

        else:
            st.info(
                "Report timestamps are not available in the API response."
            )

        st.markdown("---")

        # ---------------------------------
        # DETAILED EMERGENCY RECORDS
        # ---------------------------------

        st.markdown("### Emergency Records")

        display_columns = [
            "id",
            "area",
            "priority",
            "priority_score",
            "predicted_urgency",
            "temperature",
            "created_at"
        ]

        available_columns = [
            column for column in display_columns
            if column in df.columns
        ]

        st.dataframe(
            df[available_columns],
            use_container_width=True,
            hide_index=True
        )
