"""
Smart Recommendations Engine Module
Generates intelligent recommendations based on district data
"""

from utils.calculations import calculate_ev_per_capita

def generate_recommendations(district_data, district_name):
    """Generate smart recommendations based on district data"""
    recommendations = []
    
    # EV to charging station ratio
    ev_per_station = district_data['totalEVs'] / district_data['chargingStations']
    
    # State-specific context
    state = district_data['state']
    
    # Pollution-based recommendations
    pollution_recommendations = get_pollution_recommendations(district_data, district_name, state)
    recommendations.extend(pollution_recommendations)
    
    # Green coverage recommendations
    green_recommendations = get_green_coverage_recommendations(district_data, district_name)
    recommendations.extend(green_recommendations)
    
    # Infrastructure recommendations
    infrastructure_recommendations = get_infrastructure_recommendations(
        district_data, district_name, state, ev_per_station
    )
    recommendations.extend(infrastructure_recommendations)
    
    # Population density considerations
    population_recommendations = get_population_recommendations(district_data, district_name, state)
    recommendations.extend(population_recommendations)
    
    return recommendations

def get_pollution_recommendations(district_data, district_name, state):
    """Generate pollution-based recommendations"""
    recommendations = []
    
    if district_data['aqi'] > 100:
        recommendations.append({
            'type': 'High Priority',
            'category': 'Pollution Control',
            'recommendation': f'🚨 Critical pollution levels in {district_name}, {state}! AQI: {district_data["aqi"]}. Implement immediate EV subsidies and fast-track charging infrastructure.',
            'class': 'alert-high'
        })
    elif district_data['aqi'] > 75:
        recommendations.append({
            'type': 'Medium Priority',
            'category': 'Environmental Action',
            'recommendation': f'⚠️ Moderate pollution in {district_name}. Launch targeted EV adoption campaigns. Current AQI: {district_data["aqi"]}.',
            'class': 'alert-medium'
        })
    else:
        recommendations.append({
            'type': 'Opportunity',
            'category': 'Success Story',
            'recommendation': f'✅ {district_name} shows excellent air quality (AQI: {district_data["aqi"]})! Promote as sustainable city model for {state}.',
            'class': 'alert-good'
        })
    
    return recommendations

def get_green_coverage_recommendations(district_data, district_name):
    """Generate green coverage based recommendations"""
    recommendations = []
    
    if district_data['greenCoverage'] < 20:
        recommendations.append({
            'type': 'Infrastructure Development',
            'category': 'Green Integration',
            'recommendation': f'🌱 Low green coverage ({district_data["greenCoverage"]:.1f}%) in {district_name}. Install solar-powered charging stations and promote urban forestry.',
            'class': 'alert-medium'
        })
    elif district_data['greenCoverage'] > 40:
        recommendations.append({
            'type': 'Green Leadership',
            'category': 'Eco-Tourism',
            'recommendation': f'🌳 Outstanding green coverage ({district_data["greenCoverage"]:.1f}%)! Develop {district_name} as eco-friendly EV tourism hub.',
            'class': 'alert-good'
        })
    
    return recommendations

def get_infrastructure_recommendations(district_data, district_name, state, ev_per_station):
    """Generate infrastructure based recommendations"""
    recommendations = []
    
    # State-specific benchmarks for optimal EV to charging station ratio
    state_benchmarks = {
        'Tamil Nadu': 35, 
        'Karnataka': 30, 
        'Kerala': 25, 
        'Andhra Pradesh': 40, 
        'Telangana': 32
    }
    
    benchmark = state_benchmarks.get(state, 35)
    
    if ev_per_station > benchmark + 15:
        additional_stations = int((district_data['totalEVs'] / benchmark) - district_data['chargingStations'])
        recommendations.append({
            'type': 'Critical Infrastructure Gap',
            'category': 'Charging Network',
            'recommendation': f'⚡ Severe charging shortage! Need {additional_stations} more stations in {district_name}. Current ratio: {ev_per_station:.1f} EVs/station vs {state} target of {benchmark}.',
            'class': 'alert-high'
        })
    elif ev_per_station > benchmark:
        additional_stations = int((district_data['totalEVs'] / (benchmark-5)) - district_data['chargingStations'])
        recommendations.append({
            'type': 'Infrastructure Expansion',
            'category': 'Network Growth',
            'recommendation': f'📈 Add {additional_stations} charging stations in {district_name} to meet {state} standards. Current: {ev_per_station:.1f} EVs/station.',
            'class': 'alert-medium'
        })
    else:
        recommendations.append({
            'type': 'Infrastructure Success',
            'category': 'Best Practice',
            'recommendation': f'🏆 {district_name} exceeds {state} charging infrastructure standards! Use as model district. Ratio: {ev_per_station:.1f} EVs/station.',
            'class': 'alert-good'
        })
    
    return recommendations

def get_population_recommendations(district_data, district_name, state):
    """Generate population-based recommendations"""
    recommendations = []
    
    ev_per_capita = calculate_ev_per_capita(district_data['totalEVs'], district_data['population'])
    
    if ev_per_capita < 5:
        recommendations.append({
            'type': 'Market Development',
            'category': 'EV Penetration',
            'recommendation': f'📊 Low EV penetration in {district_name}: {ev_per_capita:.1f} EVs per 1000 people. Launch awareness campaigns and financing schemes.',
            'class': 'alert-medium'
        })
    elif ev_per_capita > 15:
        recommendations.append({
            'type': 'Market Leader',
            'category': 'Adoption Success',
            'recommendation': f'🎯 Excellent EV adoption in {district_name}: {ev_per_capita:.1f} EVs per 1000 people! Share success strategies across {state}.',
            'class': 'alert-good'
        })
    
    return recommendations

def get_priority_recommendations(recommendations):
    """Sort recommendations by priority level"""
    priority_order = {
        'Critical Infrastructure Gap': 1,
        'High Priority': 2,
        'Medium Priority': 3,
        'Infrastructure Expansion': 4,
        'Infrastructure Development': 4,
        'Market Development': 5,
        'Opportunity': 6,
        'Green Leadership': 7,
        'Infrastructure Success': 8,
        'Market Leader': 9
    }
    
    return sorted(recommendations, key=lambda x: priority_order.get(x['type'], 10))

def generate_state_level_recommendations(state_districts, state_name):
    """Generate state-level recommendations based on district analysis"""
    recommendations = []
    
    # Calculate state averages
    districts_list = list(state_districts.values())
    avg_aqi = sum(d['aqi'] for d in districts_list) / len(districts_list)
    avg_green = sum(d['greenCoverage'] for d in districts_list) / len(districts_list)
    total_evs = sum(d['totalEVs'] for d in districts_list)
    total_stations = sum(d['chargingStations'] for d in districts_list)
    
    # State-level AQI recommendation
    if avg_aqi > 85:
        recommendations.append({
            'type': 'State Policy',
            'category': 'Environmental Emergency',
            'recommendation': f'🚨 {state_name} average AQI ({avg_aqi:.0f}) requires immediate state-wide EV policy intervention.',
            'class': 'alert-high'
        })
    
    # State-level green coverage
    if avg_green < 25:
        recommendations.append({
            'type': 'State Initiative',
            'category': 'Green Infrastructure',
            'recommendation': f'🌱 Launch {state_name} Green EV Initiative. Current green coverage: {avg_green:.1f}%.',
            'class': 'alert-medium'
        })
    
    # Infrastructure planning
    state_ratio = total_evs / total_stations
    if state_ratio > 45:
        recommendations.append({
            'type': 'State Infrastructure',
            'category': 'Charging Network',
            'recommendation': f'⚡ {state_name} needs comprehensive charging infrastructure expansion. Current state ratio: {state_ratio:.1f} EVs/station.',
            'class': 'alert-high'
        })
    
    return recommendations