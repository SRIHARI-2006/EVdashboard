# 🚗 South India EV Analytics Dashboard

A comprehensive Electric Vehicle analytics dashboard for South Indian states (Tamil Nadu, Karnataka, Kerala, Andhra Pradesh & Telangana) built with Streamlit and Python.

## 🚀 Features

### 📊 **Core Analytics**
- **District Selection**: Interactive dropdown for all South Indian districts
- **Key Metrics**: Total EVs, charging stations, AQI, green coverage, EV penetration
- **Real-time Calculations**: EVs per charging station, CO₂ savings, environmental impact

### 📈 **Advanced Visualizations**
- **Sales Trends**: Monthly EV sales progression with cumulative tracking
- **Market Analysis**: Manufacturer market share distribution
- **Infrastructure Mapping**: Fast vs slow charging station breakdown
- **Environmental Correlation**: Green coverage vs EV adoption patterns
- **Performance Heatmaps**: District comparison matrices

### 🤖 **Smart Recommendations Engine**
- **Pollution-based recommendations**: Targeted actions based on AQI levels
- **Infrastructure optimization**: Calculates exact charging stations needed
- **Green integration**: Solar charging and urban forestry suggestions
- **Market penetration**: EV adoption strategies by district

### 🌿 **Environmental Integration**
- **AQI Monitoring**: Real-time air quality tracking with trend analysis
- **CO₂ Impact**: Calculates annual carbon savings from EV adoption
- **Tree Equivalency**: Converts CO₂ savings to tree planting equivalent
- **Green Coverage**: Tracks urban forest coverage and sustainability metrics

## 🗂️ Project Structure

```
south_india_ev_dashboard/
├── main.py                     # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                  # Project documentation
├── data/
│   └── district_data.py       # District data and generation functions
├── utils/
│   ├── calculations.py        # Calculation utilities
│   └── recommendations.py     # Smart recommendations engine
├── components/
│   ├── charts.py             # Chart creation functions
│   └── ui_components.py      # Reusable UI components
└── config/
    └── app_config.py         # Configuration and constants
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone/Download the Project
```bash
# Create project directory
mkdir south_india_ev_dashboard
cd south_india_ev_dashboard
```

### Step 2: Create Required Directories
```bash
mkdir data utils components config
```

### Step 3: Copy Files
Copy all the provided Python files to their respective directories as shown in the project structure above.

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run the Dashboard
```bash
streamlit run main.py
```

### Step 6: Access the Dashboard
Open your browser and navigate to: `http://localhost:8501`

## 📱 How to Use

### 1. **State & District Selection**
- Use the sidebar to select your desired state
- Choose a specific district from the filtered dropdown
- View state-level aggregated statistics in the sidebar

### 2. **Explore Key Metrics**
- Total EVs with monthly growth indicators
- Charging infrastructure ratios and coverage
- Environmental status with color-coded alerts
- EV penetration rates per capita

### 3. **Analyze Trends**
- **Sales Progression**: Track monthly EV sales and cumulative growth
- **Market Share**: View manufacturer distribution pie charts
- **Infrastructure**: Analyze charging station types and efficiency

### 4. **Review Recommendations**
- Smart recommendations based on pollution levels
- Infrastructure expansion suggestions with exact numbers
- Environmental integration opportunities
- Market development strategies

### 5. **Export Data**
- Download monthly sales data as CSV
- Export manufacturer market share data
- Get complete district comparison dataset

## 📊 Data Sources

The dashboard uses comprehensive data for **47 districts** across South India:

### **Tamil Nadu** (10 districts)
Chennai, Coimbatore, Madurai, Tiruchirappalli, Salem, Tirunelveli, Erode, Vellore, Thanjavur, Kanchipuram

### **Karnataka** (9 districts)
Bengaluru Urban, Mysuru, Mangaluru, Hubli-Dharwad, Belagavi, Kalaburagi, Tumakuru, Ballari, Shivamogga

### **Kerala** (9 districts)
Thiruvananthapuram, Kochi, Kozhikode, Kannur, Kollam, Thrissur, Alappuzha, Palakkad, Malappuram

### **Andhra Pradesh** (9 districts)
Visakhapatnam, Vijayawada, Guntur, Nellore, Kurnool, Kadapa, Tirupati, Anantapur, Rajahmundry

### **Telangana** (9 districts)
Hyderabad, Warangal, Nizamabad, Khammam, Karimnagar, Mahabubnagar, Nalgonda, Medak, Rangareddy

## 🔧 Configuration

### State-Specific Benchmarks
Each state has customized benchmarks for:
- EV per charging station targets
- AQI warning thresholds
- Green coverage targets
- EV penetration goals

### Customization Options
- **Colors**: Modify chart colors in `config/app_config.py`
- **Thresholds**: Adjust performance thresholds for different metrics
- **Recommendations**: Customize recommendation logic in `utils/recommendations.py`
- **Data**: Update district data in `data/district_data.py`

## 🎯 Key Metrics Explained

### **EV Penetration Rate**
- Calculated as: (Total EVs / Population) × 1000
- Shows EVs per 1000 residents
- Benchmarks: >15 (Excellent), 10-15 (Good), 5-10 (Average), <5 (Needs Focus)

### **Infrastructure Efficiency**
- Calculated as: Total EVs / Charging Stations
- Lower ratios indicate better infrastructure
- State-specific targets range from 25-40 EVs per station

### **Environmental Impact**
- CO₂ Savings: 2.3 tons per EV annually
- Tree Equivalent: 1 ton CO₂ = ~45 trees planted
- AQI Categories: Good (<50), Moderate (50-100), Unhealthy (>100)

## 🚀 Advanced Features

### **Smart Recommendations**
The system generates contextual recommendations based on:
- **District Performance**: Compared to state benchmarks
- **Environmental Factors**: AQI levels and green coverage
- **Infrastructure Gaps**: Charging station density analysis
- **Market Penetration**: EV adoption rates

### **Interactive Visualizations**
- **Responsive Charts**: All charts adapt to data changes
- **Hover Details**: Rich tooltips with additional information
- **Color Coding**: Intuitive color schemes for quick understanding
- **Cross-filtering**: District selection updates all visualizations

### **Performance Analytics**
- **Heatmaps**: Visual performance comparison across districts
- **Trend Analysis**: Month-over-month growth patterns  
- **Correlation Analysis**: Green coverage vs EV adoption relationships
- **Benchmarking**: State and national comparison metrics

## 🛡️ Data Privacy & Security

- All data is simulated for demonstration purposes
- No personal or sensitive information is stored
- Local processing ensures data privacy
- Exportable data contains only aggregated statistics

## 🔄 Future Enhancements

### **Planned Features**
- [ ] Real-time API integration
- [ ] Predictive analytics models
- [ ] Mobile app version
- [ ] Advanced filtering options
- [ ] Custom report generation
- [ ] Multi-language support

### **Data Integration**
- [ ] Government EV registration APIs
- [ ] Charging station real-time status
- [ ] Environmental monitoring systems
- [ ] Economic impact calculations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📧 Support

For issues or questions:
- Check the troubleshooting section below
- Review the configuration options
- Contact the development team

## 🐛 Troubleshooting

### **Common Issues**

**Dashboard won't start:**
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install --upgrade streamlit plotly pandas numpy

# Clear Streamlit cache
streamlit cache clear
```

**Charts not displaying:**
```bash
# Update Plotly
pip install --upgrade plotly

# Check browser compatibility (Chrome/Firefox recommended)
```

**Import errors:**
```bash
# Ensure all files are in correct directories
# Check that __init__.py files exist if needed
touch data/__init__.py utils/__init__.py components/__init__.py config/__init__.py
```

**Performance issues:**
```bash
# Increase memory allocation
streamlit run main.py --server.maxUploadSize=200

# Disable debug mode
streamlit run main.py --server.runOnSave=false
```

## 📈 Performance Optimization

### **For Large Datasets**
- Enable caching with `@st.cache_data`
- Use data pagination for large tables
- Implement lazy loading for charts
- Optimize DataFrame operations

### **For Better User Experience**
- Add loading spinners for data processing
- Implement error handling and user feedback
- Use progressive data loading
- Cache expensive calculations

## 🎨 Customization Guide

### **Changing Colors**
Edit `config/app_config.py`:
```python
CHART_COLORS = {
    'primary': ['#YourColor1', '#YourColor2', ...],
    'manufacturers': ['#Custom1', '#Custom2', ...],
}
```

### **Adding New Metrics**
1. Update `data/district_data.py` with new data fields
2. Add calculation functions to `utils/calculations.py`
3. Create new chart functions in `components/charts.py`
4. Update UI components in `components/ui_components.py`

### **Custom Recommendations**
Modify `utils/recommendations.py`:
```python
def custom_recommendation_logic(district_data, thresholds):
    # Your custom logic here
    return recommendations
```

## 🔗 Integration Options

### **API Integration**
Replace mock data with real APIs:
```python
# In data/district_data.py
import requests

@st.cache_data(ttl=3600)
def load_real_time_data():
    response = requests.get('your-api-endpoint')
    return response.json()
```

### **Database Connection**
Connect to databases:
```python
import sqlite3
import pandas as pd

@st.cache_data
def load_from_database():
    conn = sqlite3.connect('ev_data.db')
    df = pd.read_sql_query("SELECT * FROM districts", conn)
    return df
```

### **Cloud Deployment**

#### **Streamlit Cloud**
1. Push code to GitHub
2. Connect to Streamlit Cloud
3. Deploy automatically

#### **Docker Deployment**
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . .
RUN pip install -r requirements.txt

EXPOSE 8501
CMD ["streamlit", "run", "main.py"]
```

#### **AWS/GCP/Azure**
- Use container services (ECS, Cloud Run, Container Instances)
- Set up load balancers for high traffic
- Configure auto-scaling

## 📊 Analytics & Monitoring

### **Usage Analytics**
```python
# Add to main.py
import streamlit.analytics as st_analytics

# Track user interactions
st_analytics.track_event('district_selected', {'district': selected_district})
st_analytics.track_event('chart_viewed', {'chart_type': 'sales_trend'})
```

### **Performance Monitoring**
```python
import time
import logging

# Add timing decorators
def time_function(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        logging.info(f"{func.__name__} took {end-start:.2f} seconds")
        return result
    return wrapper
```

## 🧪 Testing

### **Unit Tests**
```python
# tests/test_calculations.py
import unittest
from utils.calculations import calculate_co2_reduction

class TestCalculations(unittest.TestCase):
    def test_co2_calculation(self):
        result = calculate_co2_reduction(1000)
        self.assertEqual(result, 2300)  # 1000 * 2.3
```

### **Integration Tests**
```python
# tests/test_integration.py
import streamlit as st
from unittest.mock import patch

def test_dashboard_loads():
    with patch('streamlit.set_page_config'):
        from main import main
        # Test dashboard initialization
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Data Sources**: Simulated based on real-world EV adoption patterns
- **Design Inspiration**: Modern dashboard best practices
- **Technology Stack**: Streamlit, Plotly, Pandas communities
- **South Indian States**: Government EV policy initiatives

## 📚 Additional Resources

### **Documentation**
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Python Documentation](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

### **EV Industry Resources**
- Ministry of Heavy Industries (India) EV policies
- State-specific EV policies and incentives
- Charging infrastructure development guidelines
- Environmental impact assessment reports

### **Similar Projects**
- Government EV dashboards
- Smart city analytics platforms
- Environmental monitoring systems
- Transportation data visualizations

---

## 🚀 Quick Start Commands

```bash
# Complete setup in one go
git clone <your-repo-url>
cd south_india_ev_dashboard
pip install -r requirements.txt
streamlit run main.py
```

Open `http://localhost:8501` and start exploring South India's EV landscape! 🎯

---

**Built with ❤️ for sustainable transportation in South India**