

import streamlit as st
import pandas as pd
import plotly.express as px


def show_overview(emergency_requests, backend_connected):

    # ---------------------------------
    # OVERVIEW HEADER
    # ---------------------------------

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

    status_col1, status_col2, status_col3 = st.columns(3)

    with status_col1:
        st.metric(
            "BACKEND STATUS",
            "ONLINE" if backend_connected else "OFFLINE"
        )

    with status_col2:
        st.metric("RECORDS LOADED", len(emergency_requests))

    with status_col3:
        st.metric(
            "MONITORING STATUS",
            "ACTIVE" if backend_connected else "PAUSED"
        )

    if backend_connected:
        st.success(
            "Live data feed connected. Emergency monitoring is active."
        )
    else:
        st.error(
            "Backend unavailable. Live emergency data cannot be fetched."
        )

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

    critical_cases_list = [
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
            st.metric("CRITICAL CASES", len(critical_cases_list))

        with risk_col2:
            st.metric("HIGH PRIORITY CASES", len(high_cases))

        with risk_col3:
            st.metric("VULNERABLE PEOPLE", vulnerable_people)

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
    # 3. LATEST CASES AND AI INTELLIGENCE
    # ---------------------------------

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
    # AI INTELLIGENCE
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
            st.info(
                "AI intelligence results will appear when emergency "
                "requests are received."
            )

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

                    category = signal.get("category", "Unknown")
                    evidence = signal.get("evidence", "")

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
                    resource_names.get(
                        key, key.replace("_", " ").title()
                    )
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
        st.info(
            "Latest case intelligence will appear here when data is available."
        )
