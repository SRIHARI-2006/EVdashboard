"""
Chart Components Module
Contains all chart creation functions
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

def create_sales_trend_chart(monthly_data, district_name):
    """Create monthly sales trend chart with cumulative data"""
    fig_trend = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Monthly sales bars
    fig_trend.add_trace(
        go.Bar(
            x=monthly_data['month'],
            y=monthly_data['sales'],
            name="Monthly Sales",
            marker_color='lightblue',
            opacity=0.7,
            hovertemplate='<b>%{x}</b><br>Monthly Sales: %{y:,}<extra></extra>'
        ),
        secondary_y=False,
    )
    
    # Cumulative line
    fig_trend.add_trace(
        go.Scatter(
            x=monthly_data['month'],
            y=monthly_data['cumulative'],
            mode='lines+markers',
            name="Cumulative EVs",
            line=dict(color='red', width=3),
            marker=dict(size=6),
            hovertemplate='<b>%{x}</b><br>Cumulative: %{y:,}<extra></extra>'
        ),
        secondary_y=True,
    )
    
    fig_trend.update_xaxes(title_text="Month")
    fig_trend.update_yaxes(title_text="Monthly Sales", secondary_y=False)
    fig_trend.update_yaxes(title_text="Cumulative EVs", secondary_y=True)
    fig_trend.update_layout(
        title=f"EV Sales Progression - {district_name}",
        height=400,
        hovermode='x unified',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    
    return fig_trend

def create_manufacturer_pie_chart(manufacturer_data, district_name):
    """Create manufacturer market share pie chart"""
    fig_pie = px.pie(
        manufacturer_data,
        values='value',
        names='name',
        title=f"Market Share by Manufacturer - {district_name}",
        color_discrete_sequence=['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4', '#84CC16']
    )
    fig_pie.update_traces(
        textposition='inside', 
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Market Share: %{percent}<br>Value: %{value}%<extra></extra>'
    )
    fig_pie.update_layout(height=400)
    
    return fig_pie

def create_charging_infrastructure_chart(district_data):
    """Create charging station breakdown chart"""
    charging_data = pd.DataFrame({
        'Type': ['Fast Charging', 'Slow Charging'],
        'Count': [district_data['fastCharging'], district_data['slowCharging']],
        'Percentage': [
            district_data['fastCharging'] / district_data['chargingStations'] * 100,
            district_data['slowCharging'] / district_data['chargingStations'] * 100
        ]
    })
    
    fig_charging = px.bar(
        charging_data,
        x='Type',
        y='Count',
        title="Charging Station Types",
        color='Type',
        color_discrete_map={'Fast Charging': '#10B981', 'Slow Charging': '#F59E0B'},
        text='Count'
    )
    fig_charging.update_traces(
        texttemplate='%{text}',
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Count: %{y}<br>Percentage: %{customdata:.1f}%<extra></extra>',
        customdata=charging_data['Percentage']
    )
    fig_charging.update_layout(height=300, showlegend=False)
    
    return fig_charging

def create_gauge_chart(district_data):
    """Create EVs per charging station gauge chart"""
    ev_per_station = district_data['totalEVs'] / district_data['chargingStations']
    
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=ev_per_station,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "EVs per Charging Station"},
        delta={'reference': 30, 'position': "top"},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 30], 'color': "lightgreen"},
                {'range': [30, 50], 'color': "yellow"},
                {'range': [50, 100], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 50
            }
        }
    ))
    fig_gauge.update_layout(height=300)
    
    return fig_gauge

def create_aqi_trend_chart(district_data, district_name):
    """Create AQI trend chart (simulated data)"""
    import numpy as np
    
    aqi_trend = pd.DataFrame({
        'Date': pd.date_range(start='2024-01-01', end='2024-12-31', freq='M'),
        'AQI': np.random.normal(district_data['aqi'], 15, 12).clip(20, 200)
    })
    
    fig_aqi = px.line(
        aqi_trend,
        x='Date',
        y='AQI',
        title=f"AQI Trend - {district_name}",
        color_discrete_sequence=['#EF4444']
    )
    
    # Add reference lines
    fig_aqi.add_hline(y=50, line_dash="dash", line_color="green", annotation_text="Good")
    fig_aqi.add_hline(y=100, line_dash="dash", line_color="orange", annotation_text="Moderate")
    fig_aqi.add_hline(y=150, line_dash="dash", line_color="red", annotation_text="Unhealthy")
    
    fig_aqi.update_layout(height=300)
    fig_aqi.update_traces(
        hovertemplate='<b>%{x}</b><br>AQI: %{y:.0f}<extra></extra>'
    )
    
    return fig_aqi

def create_state_comparison_chart(state_districts, selected_state):
    """Create state district comparison scatter plot"""
    state_df = pd.DataFrame.from_dict(state_districts, orient='index').reset_index()
    state_df.columns = ['District'] + list(state_df.columns[1:])
    
    fig_scatter = px.scatter(
        state_df,
        x='greenCoverage',
        y='totalEVs',
        size='chargingStations',
        color='aqi',
        hover_name='District',
        title=f"Green Coverage vs EV Adoption - {selected_state}",
        labels={'greenCoverage': 'Green Coverage %', 'totalEVs': 'Total EVs'},
        color_continuous_scale='RdYlGn_r'
    )
    fig_scatter.update_layout(height=300)
    
    return fig_scatter

def create_state_overview_chart(districts_data):
    """Create overview chart for all South Indian states"""
    # Group data by state
    state_summary = {}
    for district, data in districts_data.items():
        state = data['state']
        if state not in state_summary:
            state_summary[state] = {
                'totalEVs': 0,
                'chargingStations': 0,
                'districts': 0,
                'avgAQI': [],
                'avgGreen': []
            }
        
        state_summary[state]['totalEVs'] += data['totalEVs']
        state_summary[state]['chargingStations'] += data['chargingStations']
        state_summary[state]['districts'] += 1
        state_summary[state]['avgAQI'].append(data['aqi'])
        state_summary[state]['avgGreen'].append(data['greenCoverage'])
    
    # Calculate averages
    for state in state_summary:
        state_summary[state]['avgAQI'] = sum(state_summary[state]['avgAQI']) / len(state_summary[state]['avgAQI'])
        state_summary[state]['avgGreen'] = sum(state_summary[state]['avgGreen']) / len(state_summary[state]['avgGreen'])
    
    # Convert to DataFrame
    summary_df = pd.DataFrame.from_dict(state_summary, orient='index').reset_index()
    summary_df.columns = ['State', 'Total_EVs', 'Charging_Stations', 'Districts', 'Avg_AQI', 'Avg_Green']
    
    # Create multi-metric chart
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Total EVs by State', 'Charging Stations by State', 
                       'Average AQI by State', 'Average Green Coverage by State'),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )
    
    # Total EVs
    fig.add_trace(
        go.Bar(x=summary_df['State'], y=summary_df['Total_EVs'], 
               name='Total EVs', marker_color='#3B82F6'),
        row=1, col=1
    )
    
    # Charging Stations
    fig.add_trace(
        go.Bar(x=summary_df['State'], y=summary_df['Charging_Stations'], 
               name='Charging Stations', marker_color='#10B981'),
        row=1, col=2
    )
    
    # Average AQI
    fig.add_trace(
        go.Bar(x=summary_df['State'], y=summary_df['Avg_AQI'], 
               name='Avg AQI', marker_color='#EF4444'),
        row=2, col=1
    )
    
    # Average Green Coverage
    fig.add_trace(
        go.Bar(x=summary_df['State'], y=summary_df['Avg_Green'], 
               name='Avg Green Coverage', marker_color='#10B981'),
        row=2, col=2
    )
    
    fig.update_layout(height=600, showlegend=False, title_text="South India EV Overview")
    
    return fig

def create_performance_heatmap(districts_data, selected_state):
    """Create performance heatmap for districts"""
    # Filter for selected state
    state_districts = {k: v for k, v in districts_data.items() if v['state'] == selected_state}
    
    # Create performance matrix
    metrics = ['totalEVs', 'chargingStations', 'aqi', 'greenCoverage', 'areaCoverage']
    districts = list(state_districts.keys())
    
    performance_data = []
    for district in districts:
        row = []
        for metric in metrics:
            value = state_districts[district][metric]
            # Normalize values (0-100 scale)
            if metric == 'aqi':
                # Lower AQI is better, so invert
                normalized = max(0, (200 - value) / 200 * 100)
            else:
                # For other metrics, higher is better
                max_val = max([state_districts[d][metric] for d in districts])
                normalized = (value / max_val) * 100
            row.append(normalized)
        performance_data.append(row)
    
    fig_heatmap = go.Figure(data=go.Heatmap(
        z=performance_data,
        x=['Total EVs', 'Charging Stations', 'Air Quality', 'Green Coverage', 'Area Coverage'],
        y=districts,
        colorscale='RdYlGn',
        text=[[f'{val:.0f}' for val in row] for row in performance_data],
        texttemplate="%{text}",
        textfont={"size": 10},
        hovertemplate='<b>%{y}</b><br>%{x}: %{text}<extra></extra>'
    ))
    
    fig_heatmap.update_layout(
        title=f'District Performance Heatmap - {selected_state}',
        height=400
    )
    
    return fig_heatmap