# 🦠 Disease Trend Explorer - India

A comprehensive, interactive disease surveillance dashboard for India that combines synthetic data generation, automated data cleaning, and powerful visualizations to track and analyze disease patterns in real-time.

## 📊 Overview

The Disease Trend Explorer is a data-driven public health tool designed to help researchers, healthcare professionals, and policymakers visualize and understand disease dynamics across India. The application generates realistic synthetic disease data based on seasonal patterns, population factors, and historical trends, then presents it through an intuitive Streamlit interface.

## ✨ Features

### Data Generation
- **16+ Diseases**: Dengue, Malaria, COVID-19, Typhoid, Chikungunya, Tuberculosis, and more
- **14 Major States**: Population-weighted incidence rates across Indian states
- **Seasonal Patterns**: Monsoon vs Dry season variations with disease-specific peaks
- **Demographic Data**: Age groups (0-14 to 70+) and gender distribution (Male/Female/Other)
- **Severity Levels**: Mild, Moderate, Severe, and Critical case tracking

### Data Cleaning
- Automatic duplicate removal
- Outlier detection and capping using IQR method
- Missing value imputation
- Negative value correction
- Data quality validation reports

### Interactive Dashboard
- **Date Range Filters**: Select custom time periods
- **Multi-select Filters**: Choose specific diseases and states
- **Key Metrics Cards**: Total cases, daily averages, high-risk indicators
- **Time Series Analysis**: Interactive line charts with hover details
- **Geographic Analysis**: State-wise and disease-wise bar charts
- **Demographic Insights**: Age and gender distribution visualizations
- **Severity Tracking**: Distribution charts with disease-wise breakdown
- **Seasonal Patterns**: Monsoon vs Dry season comparative analysis
- **Data Export**: Download filtered data as CSV

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python)
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Plotly Express
- **Styling**: Custom CSS with animations

## 📁 Project Structure
disease_trend_explorer/
├── app.py # Main application (single file)
├── requirements.txt # Dependencies
└── README.md # Documentation

#  Use Cases
 - **Public Health Monitoring:** Track disease outbreaks and identify high-risk regions
 - **Research & Analysis:** Study disease patterns, seasonal variations, and demographic impacts
 - **Policy Making:** Data-driven decisions for resource allocation and intervention strategies
 - **Educational Tool:** Demonstrate disease surveillance concepts and data visualization

# 🔬 Data Generation Logic
 - **The synthetic data generation incorporates:**
 - *Population weighting:* Higher incidence in densely populated states
 - *Seasonal factors:* Disease-specific peak months (e.g., Dengue peaks July-October)
 - *Random variation:* Realistic noise (±30%) for natural fluctuations
 - *Demographic distribution:* Age and gender-based case distribution
 - *Severity patterns:* Disease-dependent severity probabilities

# 🎯 Future Enhancements
 - Real-time data integration from public health APIs
 - Predictive modeling for outbreak forecasting
 - Geographic heatmaps with state-level mapping
 - Export reports as PDF
 - Multi-language support (Hindi, regional languages)
 - Mobile-responsive design
 - User authentication for saved preferences