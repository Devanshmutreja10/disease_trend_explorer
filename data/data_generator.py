import numpy as np
import pandas as pd
from datetime import datetime, timedelta

class DiseaseDataGenerator:
    """Generate synthetic disease data for India"""
    
    def __init__(self):
        # Common diseases in India
        self.diseases = [
            "Dengue", "Malaria", "Typhoid", "Chikungunya", "Tuberculosis",
            "COVID-19", "Hepatitis A", "Cholera", "Japanese Encephalitis", 
            "Lymphatic Filariasis", "Leptospirosis", "Scrub Typhus",
            "Influenza", "Pneumonia", "Diarrheal Diseases", "Measles"
        ]
        
        # Indian states with their population factors
        self.states = {
            "Maharashtra": 1.4, "Delhi": 1.3, "Karnataka": 1.2,
            "Tamil Nadu": 1.15, "Uttar Pradesh": 1.5, "West Bengal": 1.1,
            "Gujarat": 1.1, "Rajasthan": 1.05, "Kerala": 1.0, "Bihar": 1.1,
            "Punjab": 0.9, "Madhya Pradesh": 1.0, "Andhra Pradesh": 0.95, 
            "Telangana": 0.9, "Haryana": 0.85, "Jharkhand": 0.8
        }
        
        # Age groups
        self.age_groups = ["0-14", "15-30", "31-50", "51-70", "70+"]
        
        # Gender
        self.genders = ["Male", "Female", "Other"]
        
        # Seasonal patterns for different diseases
        self.seasonal_patterns = {
            "Dengue": {"peak_months": [7,8,9,10], "factor": 1.8},
            "Malaria": {"peak_months": [6,7,8,9], "factor": 1.7},
            "Typhoid": {"peak_months": [5,6,7,8], "factor": 1.6},
            "Chikungunya": {"peak_months": [7,8,9], "factor": 1.9},
            "Influenza": {"peak_months": [1,2,11,12], "factor": 2.0},
            "COVID-19": {"peak_months": [3,4,5,6], "factor": 1.5},
            "Japanese Encephalitis": {"peak_months": [7,8,9], "factor": 1.7},
            "Leptospirosis": {"peak_months": [7,8,9,10], "factor": 1.6}
        }
        
    def generate_seasonal_factor(self, disease, month):
        """Generate seasonal variation factor for diseases"""
        if disease in self.seasonal_patterns:
            pattern = self.seasonal_patterns[disease]
            if month in pattern["peak_months"]:
                return pattern["factor"]
        return 1.0
    
    def generate_disease_data(self, years=3):
        """Generate synthetic disease incidence data"""
        data = []
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365*years)
        
        current_date = start_date
        total_days = (end_date - start_date).days
        
        print(f"Generating {years} years of disease data...")
        
        while current_date <= end_date:
            month = current_date.month
            season = "Monsoon" if month in [6,7,8,9,10,11] else "Dry"
            
            for state, pop_factor in self.states.items():
                for disease in self.diseases:
                    # Base incidence with random variation
                    base_incidence = np.random.uniform(5, 80)
                    
                    # Apply seasonal factor
                    seasonal_factor = self.generate_seasonal_factor(disease, month)
                    
                    # Apply state and seasonal effects
                    incidence = base_incidence * seasonal_factor * pop_factor
                    
                    # Add random noise
                    noise = np.random.uniform(0.7, 1.3)
                    incidence = incidence * noise
                    
                    # Round to integer
                    incidence = int(max(1, incidence))
                    
                    # Generate age group distribution
                    age_dist = np.random.dirichlet(np.ones(len(self.age_groups)) * 0.5)
                    age_cases = {}
                    for age, dist in zip(self.age_groups, age_dist):
                        age_key = f'Age_{age.replace("-", "_").replace("+", "_plus")}'
                        age_cases[age_key] = int(incidence * dist)
                    
                    # Generate gender distribution
                    gender_dist = np.random.dirichlet([0.48, 0.48, 0.04])
                    gender_cases = {
                        'Male': int(incidence * gender_dist[0]),
                        'Female': int(incidence * gender_dist[1]),
                        'Other': int(incidence * gender_dist[2])
                    }
                    
                    # Severity levels based on disease type
                    if disease in ["Dengue", "Malaria", "COVID-19"]:
                        severity_probs = {"Mild": 0.5, "Moderate": 0.3, "Severe": 0.15, "Critical": 0.05}
                    elif disease in ["Cholera", "Japanese Encephalitis"]:
                        severity_probs = {"Mild": 0.3, "Moderate": 0.4, "Severe": 0.2, "Critical": 0.1}
                    else:
                        severity_probs = {"Mild": 0.6, "Moderate": 0.25, "Severe": 0.1, "Critical": 0.05}
                    
                    severity_cases = {
                        'Mild': int(incidence * severity_probs["Mild"]),
                        'Moderate': int(incidence * severity_probs["Moderate"]),
                        'Severe': int(incidence * severity_probs["Severe"]),
                        'Critical': int(incidence * severity_probs["Critical"])
                    }
                    
                    data.append({
                        'Date': current_date.strftime('%Y-%m-%d'),
                        'Year': current_date.year,
                        'Month': current_date.month,
                        'Week': current_date.isocalendar()[1],
                        'State': state,
                        'Disease': disease,
                        'Incidence': incidence,
                        **age_cases,
                        **gender_cases,
                        **severity_cases,
                        'Season': season
                    })
            
            current_date += timedelta(days=1)
        
        df = pd.DataFrame(data)
        print(f"Data generation complete! Total records: {len(df):,}")
        return df