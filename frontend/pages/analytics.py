

import streamlit as st
import pandas as pd


def show_analytics(emergency_requests, backend_connected):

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

        # ---------------------------------
        # 1. DATA PREPARATION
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
        # 2. EMERGENCY OVERVIEW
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
        # 3. PRIORITY DISTRIBUTION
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
        # 4. AREA RISK INTELLIGENCE
        # ---------------------------------

        st.markdown("### Area Risk Intelligence")

        if "id" in df.columns:
            case_count_column = ("id", "count")
        else:
            case_count_column = ("priority_score", "count")

        area_risk = (
            df.groupby("area")
            .agg(
                Emergency_Cases=case_count_column,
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
        # 5. VULNERABILITY INTELLIGENCE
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
        # 6. RESOURCE DEMAND INTELLIGENCE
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
        # 7. OPERATIONAL INSIGHTS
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
        # 8. EMERGENCY REPORT TIMELINE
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
        # 9. DETAILED EMERGENCY RECORDS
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
