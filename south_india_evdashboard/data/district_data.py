"""
District Data Management Module
Contains all district data and data generation functions
"""

import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data
def load_south_india_districts():
    """Load comprehensive South Indian districts data"""
    districts = {
        # TAMIL NADU
        'Chennai': {'state': 'Tamil Nadu', 'totalEVs': 45280, 'chargingStations': 1156, 'aqi': 89, 'greenCoverage': 15.2, 'fastCharging': 723, 'slowCharging': 433, 'areaCoverage': 78.5, 'population': 7088000},
        'Coimbatore': {'state': 'Tamil Nadu', 'totalEVs': 28450, 'chargingStations': 687, 'aqi': 76, 'greenCoverage': 22.8, 'fastCharging': 401, 'slowCharging': 286, 'areaCoverage': 65.2, 'population': 3458000},
        'Madurai': {'state': 'Tamil Nadu', 'totalEVs': 18920, 'chargingStations': 445, 'aqi': 82, 'greenCoverage': 18.5, 'fastCharging': 267, 'slowCharging': 178, 'areaCoverage': 58.7, 'population': 3038000},
        'Tiruchirappalli': {'state': 'Tamil Nadu', 'totalEVs': 15670, 'chargingStations': 378, 'aqi': 79, 'greenCoverage': 21.3, 'fastCharging': 223, 'slowCharging': 155, 'areaCoverage': 54.2, 'population': 2722000},
        'Salem': {'state': 'Tamil Nadu', 'totalEVs': 12340, 'chargingStations': 298, 'aqi': 71, 'greenCoverage': 25.6, 'fastCharging': 178, 'slowCharging': 120, 'areaCoverage': 49.8, 'population': 3482000},
        'Tirunelveli': {'state': 'Tamil Nadu', 'totalEVs': 9850, 'chargingStations': 234, 'aqi': 68, 'greenCoverage': 31.2, 'fastCharging': 142, 'slowCharging': 92, 'areaCoverage': 45.3, 'population': 3077000},
        'Erode': {'state': 'Tamil Nadu', 'totalEVs': 8940, 'chargingStations': 201, 'aqi': 73, 'greenCoverage': 19.8, 'fastCharging': 118, 'slowCharging': 83, 'areaCoverage': 42.1, 'population': 2251000},
        'Vellore': {'state': 'Tamil Nadu', 'totalEVs': 7820, 'chargingStations': 187, 'aqi': 77, 'greenCoverage': 27.4, 'fastCharging': 109, 'slowCharging': 78, 'areaCoverage': 39.6, 'population': 3936000},
        'Thanjavur': {'state': 'Tamil Nadu', 'totalEVs': 6750, 'chargingStations': 156, 'aqi': 65, 'greenCoverage': 33.7, 'fastCharging': 89, 'slowCharging': 67, 'areaCoverage': 36.8, 'population': 2405000},
        'Kanchipuram': {'state': 'Tamil Nadu', 'totalEVs': 5680, 'chargingStations': 134, 'aqi': 81, 'greenCoverage': 16.9, 'fastCharging': 76, 'slowCharging': 58, 'areaCoverage': 33.2, 'population': 3998000},
        
        # KARNATAKA
        'Bengaluru Urban': {'state': 'Karnataka', 'totalEVs': 52340, 'chargingStations': 1287, 'aqi': 94, 'greenCoverage': 18.7, 'fastCharging': 847, 'slowCharging': 440, 'areaCoverage': 82.1, 'population': 13608000},
        'Mysuru': {'state': 'Karnataka', 'totalEVs': 19870, 'chargingStations': 456, 'aqi': 67, 'greenCoverage': 38.2, 'fastCharging': 271, 'slowCharging': 185, 'areaCoverage': 58.9, 'population': 3001000},
        'Mangaluru': {'state': 'Karnataka', 'totalEVs': 14520, 'chargingStations': 334, 'aqi': 72, 'greenCoverage': 42.1, 'fastCharging': 198, 'slowCharging': 136, 'areaCoverage': 51.7, 'population': 2449000},
        'Hubli-Dharwad': {'state': 'Karnataka', 'totalEVs': 11890, 'chargingStations': 278, 'aqi': 78, 'greenCoverage': 24.3, 'fastCharging': 162, 'slowCharging': 116, 'areaCoverage': 46.2, 'population': 1959000},
        'Belagavi': {'state': 'Karnataka', 'totalEVs': 9340, 'chargingStations': 215, 'aqi': 69, 'greenCoverage': 29.8, 'fastCharging': 123, 'slowCharging': 92, 'areaCoverage': 41.3, 'population': 4779000},
        'Kalaburagi': {'state': 'Karnataka', 'totalEVs': 7650, 'chargingStations': 178, 'aqi': 84, 'greenCoverage': 21.6, 'fastCharging': 102, 'slowCharging': 76, 'areaCoverage': 37.8, 'population': 2566000},
        'Tumakuru': {'state': 'Karnataka', 'totalEVs': 6420, 'chargingStations': 149, 'aqi': 71, 'greenCoverage': 26.4, 'fastCharging': 87, 'slowCharging': 62, 'areaCoverage': 34.6, 'population': 2678000},
        'Ballari': {'state': 'Karnataka', 'totalEVs': 5890, 'chargingStations': 136, 'aqi': 89, 'greenCoverage': 18.7, 'fastCharging': 78, 'slowCharging': 58, 'areaCoverage': 31.9, 'population': 2684000},
        'Shivamogga': {'state': 'Karnataka', 'totalEVs': 4780, 'chargingStations': 112, 'aqi': 63, 'greenCoverage': 45.8, 'fastCharging': 64, 'slowCharging': 48, 'areaCoverage': 28.7, 'population': 1755000},
        
        # KERALA
        'Thiruvananthapuram': {'state': 'Kerala', 'totalEVs': 21450, 'chargingStations': 487, 'aqi': 58, 'greenCoverage': 51.2, 'fastCharging': 289, 'slowCharging': 198, 'areaCoverage': 69.3, 'population': 3301000},
        'Kochi': {'state': 'Kerala', 'totalEVs': 24780, 'chargingStations': 542, 'aqi': 62, 'greenCoverage': 47.8, 'fastCharging': 321, 'slowCharging': 221, 'areaCoverage': 72.1, 'population': 2119000},
        'Kozhikode': {'state': 'Kerala', 'totalEVs': 16890, 'chargingStations': 389, 'aqi': 55, 'greenCoverage': 54.3, 'fastCharging': 231, 'slowCharging': 158, 'areaCoverage': 63.4, 'population': 3249000},
        'Kannur': {'state': 'Kerala', 'totalEVs': 12340, 'chargingStations': 287, 'aqi': 52, 'greenCoverage': 58.7, 'fastCharging': 169, 'slowCharging': 118, 'areaCoverage': 56.8, 'population': 2523000},
        'Kollam': {'state': 'Kerala', 'totalEVs': 10890, 'chargingStations': 251, 'aqi': 59, 'greenCoverage': 49.6, 'fastCharging': 148, 'slowCharging': 103, 'areaCoverage': 52.3, 'population': 2635000},
        'Thrissur': {'state': 'Kerala', 'totalEVs': 14670, 'chargingStations': 334, 'aqi': 56, 'greenCoverage': 52.9, 'fastCharging': 198, 'slowCharging': 136, 'areaCoverage': 59.7, 'population': 3121000},
        'Alappuzha': {'state': 'Kerala', 'totalEVs': 8540, 'chargingStations': 198, 'aqi': 48, 'greenCoverage': 61.4, 'fastCharging': 117, 'slowCharging': 81, 'areaCoverage': 47.9, 'population': 2127000},
        'Palakkad': {'state': 'Kerala', 'totalEVs': 9780, 'chargingStations': 223, 'aqi': 51, 'greenCoverage': 56.2, 'fastCharging': 132, 'slowCharging': 91, 'areaCoverage': 49.8, 'population': 2952000},
        'Malappuram': {'state': 'Kerala', 'totalEVs': 11560, 'chargingStations': 267, 'aqi': 54, 'greenCoverage': 53.8, 'fastCharging': 158, 'slowCharging': 109, 'areaCoverage': 54.2, 'population': 4112000},
        
        # ANDHRA PRADESH
        'Visakhapatnam': {'state': 'Andhra Pradesh', 'totalEVs': 22340, 'chargingStations': 512, 'aqi': 71, 'greenCoverage': 28.4, 'fastCharging': 304, 'slowCharging': 208, 'areaCoverage': 67.8, 'population': 2035000},
        'Vijayawada': {'state': 'Andhra Pradesh', 'totalEVs': 18670, 'chargingStations': 423, 'aqi': 86, 'greenCoverage': 19.7, 'fastCharging': 251, 'slowCharging': 172, 'areaCoverage': 61.2, 'population': 1048000},
        'Guntur': {'state': 'Andhra Pradesh', 'totalEVs': 14230, 'chargingStations': 324, 'aqi': 79, 'greenCoverage': 22.1, 'fastCharging': 192, 'slowCharging': 132, 'areaCoverage': 55.4, 'population': 4887000},
        'Nellore': {'state': 'Andhra Pradesh', 'totalEVs': 10890, 'chargingStations': 248, 'aqi': 74, 'greenCoverage': 25.8, 'fastCharging': 147, 'slowCharging': 101, 'areaCoverage': 49.7, 'population': 2966000},
        'Kurnool': {'state': 'Andhra Pradesh', 'totalEVs': 8950, 'chargingStations': 203, 'aqi': 81, 'greenCoverage': 18.3, 'fastCharging': 120, 'slowCharging': 83, 'areaCoverage': 44.1, 'population': 4053000},
        'Kadapa': {'state': 'Andhra Pradesh', 'totalEVs': 7560, 'chargingStations': 172, 'aqi': 77, 'greenCoverage': 21.9, 'fastCharging': 102, 'slowCharging': 70, 'areaCoverage': 41.3, 'population': 2884000},
        'Tirupati': {'state': 'Andhra Pradesh', 'totalEVs': 12450, 'chargingStations': 284, 'aqi': 69, 'greenCoverage': 32.6, 'fastCharging': 168, 'slowCharging': 116, 'areaCoverage': 52.8, 'population': 4171000},
        'Anantapur': {'state': 'Andhra Pradesh', 'totalEVs': 6890, 'chargingStations': 156, 'aqi': 83, 'greenCoverage': 16.4, 'fastCharging': 92, 'slowCharging': 64, 'areaCoverage': 38.2, 'population': 4081000},
        'Rajahmundry': {'state': 'Andhra Pradesh', 'totalEVs': 9340, 'chargingStations': 213, 'aqi': 72, 'greenCoverage': 27.3, 'fastCharging': 126, 'slowCharging': 87, 'areaCoverage': 46.7, 'population': 1137000},
        
        # TELANGANA
        'Hyderabad': {'state': 'Telangana', 'totalEVs': 48760, 'chargingStations': 1123, 'aqi': 92, 'greenCoverage': 14.8, 'fastCharging': 741, 'slowCharging': 382, 'areaCoverage': 79.4, 'population': 10004000},
        'Warangal': {'state': 'Telangana', 'totalEVs': 12890, 'chargingStations': 294, 'aqi': 78, 'greenCoverage': 23.7, 'fastCharging': 174, 'slowCharging': 120, 'areaCoverage': 51.2, 'population': 1135000},
        'Nizamabad': {'state': 'Telangana', 'totalEVs': 8670, 'chargingStations': 197, 'aqi': 75, 'greenCoverage': 26.1, 'fastCharging': 117, 'slowCharging': 80, 'areaCoverage': 44.8, 'population': 2551000},
        'Khammam': {'state': 'Telangana', 'totalEVs': 7340, 'chargingStations': 167, 'aqi': 71, 'greenCoverage': 31.4, 'fastCharging': 99, 'slowCharging': 68, 'areaCoverage': 41.6, 'population': 2797000},
        'Karimnagar': {'state': 'Telangana', 'totalEVs': 6890, 'chargingStations': 156, 'aqi': 73, 'greenCoverage': 28.9, 'fastCharging': 92, 'slowCharging': 64, 'areaCoverage': 39.1, 'population': 3776000},
        'Mahabubnagar': {'state': 'Telangana', 'totalEVs': 5780, 'chargingStations': 131, 'aqi': 69, 'greenCoverage': 34.2, 'fastCharging': 78, 'slowCharging': 53, 'areaCoverage': 35.7, 'population': 4039000},
        'Nalgonda': {'state': 'Telangana', 'totalEVs': 4890, 'chargingStations': 111, 'aqi': 76, 'greenCoverage': 25.8, 'fastCharging': 66, 'slowCharging': 45, 'areaCoverage': 32.4, 'population': 3707000},
        'Medak': {'state': 'Telangana', 'totalEVs': 4230, 'chargingStations': 96, 'aqi': 68, 'greenCoverage': 29.6, 'fastCharging': 57, 'slowCharging': 39, 'areaCoverage': 29.8, 'population': 3033000},
        'Rangareddy': {'state': 'Telangana', 'totalEVs': 15670, 'chargingStations': 356, 'aqi': 89, 'greenCoverage': 17.3, 'fastCharging': 211, 'slowCharging': 145, 'areaCoverage': 57.2, 'population': 5296000}
    }
    return districts

@st.cache_data
def generate_monthly_data(district_name, total_evs):
    """Generate realistic monthly EV sales data"""
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # Generate progressive sales data
    base_sales = total_evs // 12
    monthly_sales = []
    cumulative = 0
    
    # Set seed based on district for consistency
    np.random.seed(hash(district_name) % 1000)
    
    for i, month in enumerate(months):
        # Add some realistic variation and growth trend
        variation = np.random.normal(0, base_sales * 0.2)
        growth_factor = 1 + (i * 0.05)  # 5% growth per month
        sales = int(base_sales * growth_factor + variation)
        sales = max(sales, base_sales // 2)  # Ensure minimum sales
        
        cumulative += sales
        monthly_sales.append({
            'month': month,
            'sales': sales,
            'cumulative': cumulative
        })
    
    # Adjust last month to match total
    adjustment = total_evs - cumulative
    monthly_sales[-1]['sales'] += adjustment
    monthly_sales[-1]['cumulative'] = total_evs
    
    return pd.DataFrame(monthly_sales)

@st.cache_data
def generate_manufacturer_data():
    """Generate manufacturer market share data"""
    manufacturers = [
        {'name': 'Tata Motors', 'value': 32, 'color': '#3B82F6'},
        {'name': 'Mahindra', 'value': 24, 'color': '#10B981'},
        {'name': 'MG Motor', 'value': 16, 'color': '#F59E0B'},
        {'name': 'Hyundai', 'value': 13, 'color': '#EF4444'},
        {'name': 'TVS Motor', 'value': 8, 'color': '#8B5CF6'},
        {'name': 'Bajaj Auto', 'value': 4, 'color': '#06B6D4'},
        {'name': 'Others', 'value': 3, 'color': '#84CC16'}
    ]
    return pd.DataFrame(manufacturers)