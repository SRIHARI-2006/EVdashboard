"""
South India EV Analytics Dashboard - Main Application
Author: EV Analytics Team
Description: Main Streamlit application file
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ✅ Corrected import paths based on your folder structure

# Data and utility modules
from data.district_data import load_south_india_districts, generate_monthly_data, generate_manufacturer_data
from utils.calculations import get_aqi_status, get_green_status, calculate_co2_reduction
from utils.recommendations import generate_recommendations

# Components are under config/components/
from config.components.charts import (
    create_sales_trend_chart,
    create_manufacturer_pie_chart,
    create_charging_infrastructure_chart,
    create_gauge_chart
)
from config.components.ui_components import (
    render_metrics_row,
    render_recommendations,
    render_state_overview
)

# Config file
from config.app_config import PAGE_CONFIG, CUSTOM_CSS


def main():
    """Main application function"""

    # Configure Streamlit page
    st.set_page_config(**PAGE_CONFIG)

    # Apply custom CSS
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    # Header
    st.title("🚗 South India EV Analytics Dashboard")
    st.markdown(
        "**Comprehensive Electric Vehicle Analytics for Tamil Nadu, Karnataka, Kerala, Andhra Pradesh & Telangana**"
    )

    # Load data
    districts_data = load_south_india_districts()
    manufacturer_data = generate_manufacturer_data()

    # Sidebar for state and district selection
    st.sidebar.header("🗺️ Location Selection")

    # Group districts by state
    states = sorted(list(set([data["state"] for data in districts_data.values()])))
    selected_state = st.sidebar.selectbox("Select State:", states)

    # Filter districts by selected state
    state_districts = {k: v for k, v in districts_data.items() if v["state"] == selected_state}
    district_names = list(state_districts.keys())

    selected_district = st.sidebar.selectbox(
        f"Select District in {selected_state}:", district_names, index=0
    )

    # Render state overview in sidebar
    render_state_overview(selected_state, state_districts)

    # Get selected district data
    district_data = districts_data[selected_district]
    monthly_data = generate_monthly_data(selected_district, district_data["totalEVs"])

    # Render key metrics
    render_metrics_row(selected_district, selected_state, district_data)

    # Charts section
    st.subheader("📈 EV Sales Trends & Analysis")

    col1, col2 = st.columns(2)

    with col1:
        # Monthly sales trend
        fig_trend = create_sales_trend_chart(monthly_data, selected_district)
        st.plotly_chart(fig_trend, use_container_width=True)

    with col2:
        # Manufacturer pie chart
        fig_pie = create_manufacturer_pie_chart(manufacturer_data, selected_district)
        st.plotly_chart(fig_pie, use_container_width=True)

    # Infrastructure analysis
    st.subheader("🔌 Charging Infrastructure Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:
        # Charging station breakdown
        fig_charging = create_charging_infrastructure_chart(district_data)
        st.plotly_chart(fig_charging, use_container_width=True)

    with col2:
        # EVs per charging station gauge
        fig_gauge = create_gauge_chart(district_data)
        st.plotly_chart(fig_gauge, use_container_width=True)

    with col3:
        # Area coverage and environmental impact
        st.markdown("### 🗺️ Infrastructure Coverage")
        st.progress(district_data["areaCoverage"] / 100)
        st.write(f"**{district_data['areaCoverage']:.1f}%** area coverage")

        # CO2 reduction calculation
        co2_saved = calculate_co2_reduction(district_data["totalEVs"])
        st.markdown("### 🌍 Environmental Impact")
        st.success(f"**{co2_saved:,.0f} tons** CO₂ saved annually")
        st.info(f"Equivalent to planting **{co2_saved*45:,.0f}** trees")

    # Smart Recommendations Engine
    st.subheader("🤖 Smart Recommendations Engine")
    recommendations = generate_recommendations(district_data, selected_district)
    render_recommendations(recommendations)

    # Environmental integration section
    render_environmental_dashboard(districts_data, selected_district, selected_state)

    # District comparison table
    render_district_comparison(districts_data, selected_district, selected_state)

    # Data export functionality
    render_export_section(monthly_data, manufacturer_data, districts_data, selected_district)


def render_environmental_dashboard(districts_data, selected_district, selected_state):
    """Render environmental integration dashboard"""
    st.subheader("🌿 Environmental Integration Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        import numpy as np

        district_data = districts_data[selected_district]
        aqi_trend = pd.DataFrame(
            {
                "Date": pd.date_range(start="2024-01-01", end="2024-12-31", freq="M"),
                "AQI": np.random.normal(district_data["aqi"], 15, 12).clip(20, 200),
            }
        )

        fig_aqi = px.line(
            aqi_trend,
            x="Date",
            y="AQI",
            title=f"AQI Trend - {selected_district}",
            color_discrete_sequence=["#EF4444"],
        )
        fig_aqi.add_hline(y=50, line_dash="dash", line_color="green", annotation_text="Good")
        fig_aqi.add_hline(y=100, line_dash="dash", line_color="orange", annotation_text="Moderate")
        fig_aqi.add_hline(y=150, line_dash="dash", line_color="red", annotation_text="Unhealthy")
        fig_aqi.update_layout(height=300)
        st.plotly_chart(fig_aqi, use_container_width=True)


def render_district_comparison(districts_data, selected_district, selected_state):
    """Render district comparison table"""
    st.subheader(f"📊 {selected_state} District Comparison")

    # Filter data for selected state
    state_districts = {k: v for k, v in districts_data.items() if v["state"] == selected_state}
    comparison_df = pd.DataFrame.from_dict(state_districts, orient="index")
    comparison_df["EV_per_Station"] = comparison_df["totalEVs"] / comparison_df["chargingStations"]
    comparison_df["EV_per_1000_people"] = (
        comparison_df["totalEVs"] / comparison_df["population"]
    ) * 1000
    comparison_df = comparison_df.round(1)

    display_columns = [
        "totalEVs",
        "chargingStations",
        "EV_per_Station",
        "aqi",
        "greenCoverage",
        "areaCoverage",
        "EV_per_1000_people",
    ]
    comparison_display = comparison_df[display_columns].copy()
    comparison_display.columns = [
        "Total EVs",
        "Charging Stations",
        "EVs/Station",
        "AQI",
        "Green Coverage %",
        "Area Coverage %",
        "EVs per 1000 people",
    ]

    def highlight_selected(x):
        return ["background-color: lightblue" if x.name == selected_district else "" for _ in x]

    st.dataframe(
        comparison_display.style.apply(highlight_selected, axis=1),
        use_container_width=True,
    )


def render_export_section(monthly_data, manufacturer_data, districts_data, selected_district):
    """Render data export section"""
    st.subheader("📁 Data Export")
    col1, col2, col3 = st.columns(3)

    with col1:
        csv = monthly_data.to_csv(index=False)
        st.download_button(
            label="📊 Download Monthly Sales CSV",
            data=csv,
            file_name=f"{selected_district}_monthly_ev_data.csv",
            mime="text/csv",
        )

    with col2:
        csv = manufacturer_data.to_csv(index=False)
        st.download_button(
            label="🏭 Download Manufacturer CSV",
            data=csv,
            file_name="manufacturer_market_share.csv",
            mime="text/csv",
        )

    with col3:
        comparison_df = pd.DataFrame.from_dict(districts_data, orient="index")
        csv = comparison_df.to_csv()
        st.download_button(
            label="🗺️ Download Districts CSV",
            data=csv,
            file_name="south_india_ev_data.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()
