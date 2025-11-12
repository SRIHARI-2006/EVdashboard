"""
UI Components Module
Contains reusable UI components for the dashboard
"""

import streamlit as st
import numpy as np
from utils.calculations import get_aqi_status, get_green_status, calculate_state_totals

def render_metrics_row(selected_district, selected_state, district_data):
    """Render the key metrics row"""
    st.subheader(f"📊 {selected_district}, {selected_state} - Key Metrics Overview")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            label="🚗 Total EVs",
            value=f"{district_data['totalEVs']:,}",
            delta=f"+{district_data['totalEVs']//12} monthly avg"
        )
    
    with col2:
        st.metric(
            label="⚡ Charging Stations",
            value=f"{district_data['chargingStations']:,}",
            delta=f"{district_data['totalEVs']/district_data['chargingStations']:.1f} EVs/Station"
        )
    
    with col3:
        aqi_status, aqi_emoji = get_aqi_status(district_data['aqi'])
        st.metric(
            label=f"🌪️ AQI {aqi_emoji}",
            value=f"{district_data['aqi']}",
            delta=aqi_status
        )
    
    with col4:
        green_status, green_emoji = get_green_status(district_data['greenCoverage'])
        st.metric(
            label=f"🌳 Green Coverage {green_emoji}",
            value=f"{district_data['greenCoverage']:.1f}%",
            delta=green_status
        )
    
    with col5:
        ev_per_capita = (district_data['totalEVs'] / district_data['population']) * 1000
        st.metric(
            label="👥 EV Penetration",
            value=f"{ev_per_capita:.1f}/1K",
            delta="EVs per 1000 people"
        )

def render_state_overview(selected_state, state_districts):
    """Render state overview in sidebar"""
    st.sidebar.markdown(f"""
    <div class="state-header">
        📍 {selected_state}
    </div>
    """, unsafe_allow_html=True)
    
    state_totals = calculate_state_totals(state_districts)
    
    st.sidebar.metric("State Total EVs", f"{state_totals['total_evs']:,}")
    st.sidebar.metric("State Charging Stations", f"{state_totals['total_stations']:,}")
    st.sidebar.metric("Average AQI", f"{state_totals['avg_aqi']:.0f}")
    st.sidebar.metric("Average Green Coverage", f"{state_totals['avg_green']:.1f}%")
    st.sidebar.metric("EV Penetration Rate", f"{state_totals['ev_per_capita']:.1f}/1K people")

def render_recommendations(recommendations):
    """Render smart recommendations section"""
    for rec in recommendations:
        st.markdown(f"""
        <div class="recommendation-box {rec['class']}">
            <h4>{rec['type']} - {rec['category']}</h4>
            <p>{rec['recommendation']}</p>
        </div>
        """, unsafe_allow_html=True)

def render_district_performance_card(district_name, district_data):
    """Render individual district performance card"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"**{district_name}**")
        st.metric("EVs", f"{district_data['totalEVs']:,}")
    
    with col2:
        st.metric("Stations", f"{district_data['chargingStations']:,}")
        
    with col3:
        aqi_status, aqi_emoji = get_aqi_status(district_data['aqi'])
        st.metric(f"AQI {aqi_emoji}", f"{district_data['aqi']}")

def render_infrastructure_status(district_data):
    """Render infrastructure status indicators"""
    ev_per_station = district_data['totalEVs'] / district_data['chargingStations']
    
    # Infrastructure efficiency indicator
    if ev_per_station <= 25:
        status_color = "🟢"
        status_text = "Excellent"
    elif ev_per_station <= 35:
        status_color = "🟡"
        status_text = "Good"
    elif ev_per_station <= 50:
        status_color = "🟠"
        status_text = "Needs Improvement"
    else:
        status_color = "🔴"
        status_text = "Critical"
    
    st.markdown(f"""
    ### Infrastructure Status {status_color}
    **{status_text}** - {ev_per_station:.1f} EVs per charging station
    """)
    
    # Progress bars for different metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Fast Charging Coverage**")
        fast_charging_pct = district_data['fastCharging'] / district_data['chargingStations']
        st.progress(fast_charging_pct)
        st.write(f"{fast_charging_pct*100:.1f}% ({district_data['fastCharging']} stations)")
    
    with col2:
        st.markdown("**Area Coverage**")
        st.progress(district_data['areaCoverage']/100)
        st.write(f"{district_data['areaCoverage']:.1f}% area covered")

def render_environmental_indicators(district_data, district_name):
    """Render environmental status indicators"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        aqi_status, aqi_emoji = get_aqi_status(district_data['aqi'])
        st.markdown(f"""
        ### Air Quality {aqi_emoji}
        **{district_data['aqi']} AQI**  
        Status: {aqi_status}
        """)
    
    with col2:
        green_status, green_emoji = get_green_status(district_data['greenCoverage'])
        st.markdown(f"""
        ### Green Coverage {green_emoji}
        **{district_data['greenCoverage']:.1f}%**  
        Status: {green_status}
        """)
    
    with col3:
        co2_saved = district_data['totalEVs'] * 2.3
        st.markdown(f"""
        ### CO₂ Impact 🌍
        **{co2_saved:,.0f} tons** saved  
        **{co2_saved*45:,.0f}** trees equivalent
        """)

def render_comparison_table_styled(comparison_df, selected_district):
    """Render styled comparison table"""
    def highlight_selected(x):
        return ['background-color: lightblue; font-weight: bold' if x.name == selected_district else '' for _ in x]
    
    def color_aqi(val):
        if val <= 50:
            return 'background-color: #d4edda'  # Green
        elif val <= 100:
            return 'background-color: #fff3cd'  # Yellow
        else:
            return 'background-color: #f8d7da'  # Red
    
    def color_green_coverage(val):
        if val >= 40:
            return 'background-color: #d4edda'  # Green
        elif val >= 25:
            return 'background-color: #fff3cd'  # Yellow
        else:
            return 'background-color: #f8d7da'  # Red
    
    styled_df = comparison_df.style.apply(highlight_selected, axis=1)
    
    # Apply conditional formatting to specific columns if they exist
    if 'aqi' in comparison_df.columns:
        styled_df = styled_df.applymap(color_aqi, subset=['aqi'])
    if 'greenCoverage' in comparison_df.columns:
        styled_df = styled_df.applymap(color_green_coverage, subset=['greenCoverage'])
    
    st.dataframe(styled_df, use_container_width=True)

def render_key_insights(district_data, district_name, state_name):
    """Render key insights section"""
    st.subheader("🔍 Key Insights")
    
    insights = []
    
    # EV adoption insight
    ev_per_capita = (district_data['totalEVs'] / district_data['population']) * 1000
    if ev_per_capita > 15:
        insights.append(f"🎯 {district_name} is a leader in EV adoption with {ev_per_capita:.1f} EVs per 1000 residents")
    elif ev_per_capita < 5:
        insights.append(f"📈 {district_name} has significant growth potential with only {ev_per_capita:.1f} EVs per 1000 residents")
    
    # Infrastructure insight
    ev_per_station = district_data['totalEVs'] / district_data['chargingStations']
    if ev_per_station > 50:
        insights.append(f"⚡ Charging infrastructure is strained with {ev_per_station:.1f} EVs per station")
    elif ev_per_station < 25:
        insights.append(f"🏆 Excellent charging infrastructure with only {ev_per_station:.1f} EVs per station")
    
    # Environmental insight
    if district_data['aqi'] < 60 and district_data['greenCoverage'] > 40:
        insights.append(f"🌿 {district_name} excels in environmental sustainability")
    elif district_data['aqi'] > 90:
        insights.append(f"🚨 Air quality requires immediate attention in {district_name}")
    
    # Fast charging insight
    fast_charging_ratio = district_data['fastCharging'] / district_data['chargingStations']
    if fast_charging_ratio > 0.7:
        insights.append(f"⚡ Strong fast-charging network with {fast_charging_ratio*100:.0f}% fast chargers")
    elif fast_charging_ratio < 0.5:
        insights.append(f"🔌 Need more fast chargers - currently only {fast_charging_ratio*100:.0f}%")
    
    for i, insight in enumerate(insights):
        st.markdown(f"{i+1}. {insight}")

def render_export_buttons(monthly_data, manufacturer_data, districts_data, selected_district):
    """Render data export buttons"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        csv1 = monthly_data.to_csv(index=False)
        st.download_button(
            label="📊 Download Monthly Data",
            data=csv1,
            file_name=f"{selected_district}_monthly_ev_data.csv",
            mime="text/csv",
            help="Download monthly EV sales data for the selected district"
        )
    
    with col2:
        csv2 = manufacturer_data.to_csv(index=False)
        st.download_button(
            label="🏭 Download Market Share",
            data=csv2,
            file_name="manufacturer_market_share.csv",
            mime="text/csv",
            help="Download manufacturer market share data"
        )
    
    with col3:
        import pandas as pd
        comparison_df = pd.DataFrame.from_dict(districts_data, orient='index')
        csv3 = comparison_df.to_csv()
        st.download_button(
            label="🗺️ Download All Districts",
            data=csv3,
            file_name="south_india_ev_data.csv",
            mime="text/csv",
            help="Download complete dataset for all South Indian districts"
        )

def render_loading_placeholder():
    """Render loading placeholder"""
    with st.spinner('Loading dashboard data...'):
        st.empty()

def render_error_message(error_msg):
    """Render error message"""
    st.error(f"⚠️ Error: {error_msg}")
    st.info("Please try refreshing the page or contact support if the issue persists.")

def render_success_message(message):
    """Render success message"""
    st.success(f"✅ {message}")

def render_info_box(title, content, icon="ℹ️"):
    """Render information box"""
    st.markdown(f"""
    <div style="
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    ">
        <h4>{icon} {title}</h4>
        <p>{content}</p>
    </div>
    """, unsafe_allow_html=True)

def render_stats_cards(stats_data):
    """Render statistics cards in a grid"""
    cols = st.columns(len(stats_data))
    
    for i, (title, value, delta, icon) in enumerate(stats_data):
        with cols[i]:
            st.metric(
                label=f"{icon} {title}",
                value=value,
                delta=delta
            )