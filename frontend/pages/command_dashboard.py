

import streamlit as st
import pandas as pd


def show_command_dashboard(emergency_requests, backend_connected):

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
