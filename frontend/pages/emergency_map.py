

import streamlit as st
import pydeck as pdk
import pandas as pd


def show_emergency_map(emergency_requests, backend_connected):

    st.title("Emergency Intelligence Map")
    st.caption("Geospatial monitoring of winter emergency locations.")

    if not backend_connected:
        st.error("Backend connection unavailable.")

    elif not emergency_requests:
        st.info("No emergency locations available.")

    else:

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
