"""
Calculation Utilities Module
Contains all calculation and status functions
"""

def get_aqi_status(aqi):
    """Get AQI status and color"""
    if aqi <= 50:
        return "Good", "🟢"
    elif aqi <= 100:
        return "Moderate", "🟡"
    elif aqi <= 150:
        return "Unhealthy for Sensitive", "🟠"
    else:
        return "Unhealthy", "🔴"

def get_green_status(coverage):
    """Get green coverage status"""
    if coverage >= 40:
        return "Excellent", "🟢"
    elif coverage >= 25:
        return "Good", "🟡"
    elif coverage >= 15:
        return "Average", "🟠"
    else:
        return "Needs Improvement", "🔴"

def calculate_co2_reduction(total_evs):
    """Calculate CO2 reduction from EV adoption"""
    # Assume each EV saves 2.3 tons of CO2 per year compared to ICE vehicle
    co2_saved = total_evs * 2.3
    return co2_saved

def calculate_ev_per_capita(total_evs, population):
    """Calculate EVs per capita (per 1000 people)"""
    return (total_evs / population) * 1000

def calculate_charging_efficiency(total_evs, charging_stations):
    """Calculate EVs per charging station ratio"""
    return total_evs / charging_stations

def get_infrastructure_grade(ev_per_station, state_benchmark=35):
    """Get infrastructure efficiency grade"""
    if ev_per_station <= state_benchmark - 10:
        return "Excellent", "🟢", "A+"
    elif ev_per_station <= state_benchmark:
        return "Good", "🟡", "B+"
    elif ev_per_station <= state_benchmark + 15:
        return "Needs Improvement", "🟠", "C"
    else:
        return "Critical", "🔴", "D"

def calculate_tree_equivalent(co2_tons):
    """Calculate tree planting equivalent for CO2 reduction"""
    # One tree absorbs approximately 22 kg (0.022 tons) of CO2 per year
    return int(co2_tons / 0.022)

def get_market_penetration_status(ev_per_capita):
    """Get market penetration status based on EVs per capita"""
    if ev_per_capita >= 20:
        return "Market Leader", "🏆"
    elif ev_per_capita >= 10:
        return "High Adoption", "📈"
    elif ev_per_capita >= 5:
        return "Growing Market", "🌱"
    else:
        return "Emerging Market", "🔄"

def calculate_state_totals(state_districts):
    """Calculate aggregate statistics for a state"""
    totals = {
        'total_evs': sum([d['totalEVs'] for d in state_districts.values()]),
        'total_stations': sum([d['chargingStations'] for d in state_districts.values()]),
        'avg_aqi': sum([d['aqi'] for d in state_districts.values()]) / len(state_districts),
        'avg_green': sum([d['greenCoverage'] for d in state_districts.values()]) / len(state_districts),
        'total_population': sum([d['population'] for d in state_districts.values()]),
        'avg_coverage': sum([d['areaCoverage'] for d in state_districts.values()]) / len(state_districts)
    }
    
    # Calculate derived metrics
    totals['ev_per_station'] = totals['total_evs'] / totals['total_stations']
    totals['ev_per_capita'] = (totals['total_evs'] / totals['total_population']) * 1000
    totals['co2_saved'] = calculate_co2_reduction(totals['total_evs'])
    
    return totals