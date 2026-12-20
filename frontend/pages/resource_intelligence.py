

import streamlit as st
import pandas as pd


def show_resource_intelligence(emergency_requests, backend_connected):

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
