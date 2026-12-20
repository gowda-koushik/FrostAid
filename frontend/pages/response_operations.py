

import streamlit as st
import pandas as pd
import requests

from datetime import datetime, timezone


def show_response_operations(
    emergency_requests,
    backend_connected,
    api_url
):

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

        # ---------------------------------
        # 1. OPERATIONAL STATISTICS
        # ---------------------------------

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

        # ---------------------------------
        # 2. UNASSIGNED EMERGENCY ALERTS
        # ---------------------------------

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

        # ---------------------------------
        # 3. CASE SELECTION
        # ---------------------------------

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

        # ---------------------------------
        # 4. RESPONSE MANAGEMENT FORM
        # ---------------------------------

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
                placeholder=(
                    "Enter response updates and operational notes..."
                )
            )

            submit_response = st.form_submit_button(
                "UPDATE EMERGENCY RESPONSE",
                use_container_width=True
            )

        # ---------------------------------
        # 5. SAVE RESPONSE TO BACKEND
        # ---------------------------------

        if submit_response:

            payload = {
                "response_status": selected_status,
                "assigned_team": assigned_team.strip() or None,
                "allocated_resources": allocated_resources,
                "response_notes": response_notes.strip() or None
            }

            try:

                update_response = requests.patch(
                    f"{api_url}/requests/{case_id}/response",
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

        # 6.1 RESPONSE STATUS DISTRIBUTION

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

        # 6.2 TEAM-WISE WORKLOAD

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

        # 6.3 TEAM-WISE RESOURCE DEPLOYMENT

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

        # 6.4 OPERATIONAL PERFORMANCE SUMMARY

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

        col2.metric("ACTIVE CASES", active_cases)
        col3.metric("RESOLVED CASES", resolved_cases)
        col4.metric("UNASSIGNED CASES", total_cases - assigned_cases)

        # 6.5 OPERATIONAL INSIGHTS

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

        # 7.1 COLLECT RESOLVED EMERGENCY RECORDS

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

        # 7.2 OVERALL RESOLUTION METRICS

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

            col1.metric("RESOLVED EMERGENCIES", resolved_count)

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

            col1.metric("RESOLVED EMERGENCIES", resolved_count)

            col2.metric(
                "OVERALL RESOLUTION RATE",
                f"{resolution_rate:.1f}%"
            )

            st.info(
                "Resolution-time analysis will appear "
                "after the first emergency is successfully resolved."
            )

        # 7.3 PRIORITY-WISE RESOLUTION RATE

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

        # 7.4 TEAM-WISE RESOLUTION PERFORMANCE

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

        # 7.5 RESPONSE EFFECTIVENESS INSIGHTS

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

        # 8.1 RESPONSE SLA TARGETS
        # Illustrative prototype targets, not official standards.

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

        # 8.2 ANALYSE ACTIVE EMERGENCIES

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

        # 8.3 SLA OVERVIEW

        st.markdown("#### SLA Monitoring Overview")

        total_active = len(active_emergencies)
        total_overdue = len(overdue_emergencies)
        within_target = total_active - total_overdue

        col1, col2, col3 = st.columns(3)

        col1.metric("ACTIVE EMERGENCIES", total_active)
        col2.metric("OVERDUE EMERGENCIES", total_overdue)
        col3.metric("WITHIN SLA TARGET", within_target)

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

        # 8.4 OVERDUE RESPONSE ALERTS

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

        # 8.5 CRITICAL CASE WATCHLIST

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

        # 8.6 ESCALATION RECOMMENDATIONS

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

                    st.write("**Response Status:**", status)
                    st.write("**Assigned Team:**", team)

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
