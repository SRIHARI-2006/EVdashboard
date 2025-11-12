"""
Application Configuration Module
Contains all configuration settings and constants
"""

# Streamlit page configuration
PAGE_CONFIG = {
    "page_title": "South India EV Analytics Dashboard",
    "page_icon": "🚗",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Custom CSS styling
CUSTOM_CSS = """
<style>
    .metric-card {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .recommendation-box {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .alert-high { 
        border-left-color: #ff4444;
        background: #ffebee;
    }
    .alert-medium { 
        border-left-color: #ffaa00;
        background: #fff8e1;
    }
    .alert-good { 
        border-left-color: #00aa44;
        background: #e8f5e8;
    }
    .state-header {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        padding: 0.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        font-weight: bold;
    }
    .big-font { 
        font-size: 24px !important; 
        font-weight: bold; 
    }
    .success-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .info-card {
        background: #e3f2fd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #2196f3;
        margin: 0.5rem 0;
    }
    .warning-card {
        background: #fff3e0;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ff9800;
        margin: 0.5rem 0;
    }
    .error-card {
        background: #ffebee;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #f44336;
        margin: 0.5rem 0;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom metric styling */
    .metric-container {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #1f77b4;
    }
    
    /* Table styling */
    .dataframe th {
        background-color: #f0f2f6 !important;
        color: #333 !important;
        font-weight: bold !important;
    }
    
    /* Button styling */
    .stDownloadButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    
    .stDownloadButton > button:hover {
        background: linear-gradient(45deg, #764ba2, #667eea);
    }
</style>
"""

# State-specific configuration
STATE_BENCHMARKS = {
    'Tamil Nadu': {
        'ev_per_station_target': 35,
        'aqi_warning_threshold': 85,
        'green_coverage_target': 25,
        'ev_per_capita_target': 10
    },
    'Karnataka': {
        'ev_per_station_target': 30,
        'aqi_warning_threshold': 80,
        'green_coverage_target': 30,
        'ev_per_capita_target': 12
    },
    'Kerala': {
        'ev_per_station_target': 25,
        'aqi_warning_threshold': 70,
        'green_coverage_target': 50,
        'ev_per_capita_target': 15
    },
    'Andhra Pradesh': {
        'ev_per_station_target': 40,
        'aqi_warning_threshold': 85,
        'green_coverage_target': 20,
        'ev_per_capita_target': 8
    },
    'Telangana': {
        'ev_per_station_target': 32,
        'aqi_warning_threshold': 90,
        'green_coverage_target': 18,
        'ev_per_capita_target': 10
    }
}

# Chart color palettes
CHART_COLORS = {
    'primary': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6'],
    'manufacturers': ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#06B6D4', '#84CC16'],
    'infrastructure': {'fast': '#10B981', 'slow': '#F59E0B'},
    'aqi_scale': ['#4CAF50', '#FFEB3B', '#FF9800', '#F44336'],
    'green_scale': ['#F44336', '#FF9800', '#FFEB3B', '#4CAF50']
}

# AQI thresholds and categories
AQI_CATEGORIES = {
    'good': {'max': 50, 'color': '#4CAF50', 'emoji': '🟢'},
    'moderate': {'max': 100, 'color': '#FFEB3B', 'emoji': '🟡'},
    'unhealthy_sensitive': {'max': 150, 'color': '#FF9800', 'emoji': '🟠'},
    'unhealthy': {'max': 200, 'color': '#F44336', 'emoji': '🔴'},
    'very_unhealthy': {'max': 300, 'color': '#9C27B0', 'emoji': '🟣'},
    'hazardous': {'max': 500, 'color': '#795548', 'emoji': '🟤'}
}

# Green coverage categories
GREEN_COVERAGE_CATEGORIES = {
    'excellent': {'min': 40, 'color': '#4CAF50', 'emoji': '🟢'},
    'good': {'min': 25, 'color': '#FFEB3B', 'emoji': '🟡'},
    'average': {'min': 15, 'color': '#FF9800', 'emoji': '🟠'},
    'poor': {'min': 0, 'color': '#F44336', 'emoji': '🔴'}
}

# Dashboard metrics configuration
METRICS_CONFIG = {
    'total_evs': {
        'icon': '🚗',
        'label': 'Total EVs',
        'format': 'number',
        'delta_type': 'monthly_growth'
    },
    'charging_stations': {
        'icon': '⚡',
        'label': 'Charging Stations',
        'format': 'number',
        'delta_type': 'ratio'
    },
    'aqi': {
        'icon': '🌪️',
        'label': 'AQI Status',
        'format': 'number',
        'delta_type': 'status'
    },
    'green_coverage': {
        'icon': '🌳',
        'label': 'Green Coverage',
        'format': 'percentage',
        'delta_type': 'status'
    },
    'ev_penetration': {
        'icon': '👥',
        'label': 'EV Penetration',
        'format': 'per_capita',
        'delta_type': 'description'
    }
}

# Export file configurations
EXPORT_CONFIG = {
    'monthly_data': {
        'filename_template': '{district}_monthly_ev_data.csv',
        'columns': ['month', 'sales', 'cumulative']
    },
    'manufacturer_data': {
        'filename_template': 'manufacturer_market_share.csv',
        'columns': ['name', 'value', 'color']
    },
    'districts_data': {
        'filename_template': 'south_india_ev_data.csv',
        'columns': 'all'
    }
}

# Performance thresholds
PERFORMANCE_THRESHOLDS = {
    'ev_per_station': {
        'excellent': 25,
        'good': 35,
        'fair': 50,
        'poor': 50
    },
    'aqi': {
        'excellent': 50,
        'good': 75,
        'fair': 100,
        'poor': 100
    },
    'green_coverage': {
        'excellent': 40,
        'good': 25,
        'fair': 15,
        'poor': 15
    },
    'area_coverage': {
        'excellent': 80,
        'good': 60,
        'fair': 40,
        'poor': 40
    }
}

# Recommendation priority levels
RECOMMENDATION_PRIORITIES = {
    'critical': 1,
    'high': 2,
    'medium': 3,
    'low': 4,
    'info': 5
}

# Environmental impact constants
ENVIRONMENTAL_CONSTANTS = {
    'co2_per_ev_annually': 2.3,  # tons
    'co2_per_tree_annually': 0.022,  # tons
    'km_per_liter_ice': 15,  # average ICE vehicle efficiency
    'co2_per_liter_fuel': 2.31,  # kg
    'average_km_per_year': 12000
}

# API endpoints (for future integration)
API_ENDPOINTS = {
    'ev_data': '/api/v1/ev-data',
    'charging_stations': '/api/v1/charging-stations',
    'environmental_data': '/api/v1/environmental',
    'manufacturer_data': '/api/v1/manufacturers'
}

# Cache configuration
CACHE_CONFIG = {
    'ttl': 3600,  # 1 hour
    'max_entries': 1000,
    'allow_output_mutation': True
}

# Feature flags
FEATURE_FLAGS = {
    'enable_real_time_data': False,
    'enable_prediction_models': False,
    'enable_advanced_analytics': True,
    'enable_export_functionality': True,
    'enable_comparison_tools': True,
    'enable_recommendation_engine': True
}