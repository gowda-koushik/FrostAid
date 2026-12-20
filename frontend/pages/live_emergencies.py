

import streamlit as st


def show_live_emergencies(emergency_requests, backend_connected):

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
