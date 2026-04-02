import pandas as pd
import numpy as np

class DataCleaner:
    """Clean and preprocess disease data"""
    
    @staticmethod
    def clean_data(df):
        """Perform comprehensive data cleaning operations"""
        
        print("Starting data cleaning process...")
        
        # Create a copy to avoid modifying original
        df_clean = df.copy()
        
        # 1. Remove duplicates
        initial_rows = len(df_clean)
        df_clean = df_clean.drop_duplicates()
        print(f"Removed {initial_rows - len(df_clean)} duplicate rows")
        
        # 2. Handle missing values
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        missing_before = df_clean[numeric_cols].isnull().sum().sum()
        df_clean[numeric_cols] = df_clean[numeric_cols].fillna(0)
        print(f"Filled {missing_before} missing values")
        
        # 3. Remove outliers using IQR method (capping)
        outlier_cols = ['Incidence', 'Mild', 'Moderate', 'Severe', 'Critical']
        outliers_capped = 0
        
        for col in outlier_cols:
            if col in df_clean.columns:
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = max(0, Q1 - 1.5 * IQR)
                upper_bound = Q3 + 1.5 * IQR
                
                # Count outliers before capping
                outliers = ((df_clean[col] < lower_bound) | (df_clean[col] > upper_bound)).sum()
                outliers_capped += outliers
                
                # Cap outliers
                df_clean[col] = df_clean[col].clip(lower=lower_bound, upper=upper_bound)
        
        print(f"Capped {outliers_capped} outlier values")
        
        # 4. Ensure no negative values
        negative_before = (df_clean[numeric_cols] < 0).sum().sum()
        for col in numeric_cols:
            df_clean[col] = df_clean[col].clip(lower=0)
        print(f"Fixed {negative_before} negative values")
        
        # 5. Convert Date to datetime
        df_clean['Date'] = pd.to_datetime(df_clean['Date'])
        
        # 6. Add derived columns
        df_clean['Week_Number'] = df_clean['Date'].dt.isocalendar().week
        df_clean['Day_Name'] = df_clean['Date'].dt.day_name()
        df_clean['Is_Weekend'] = df_clean['Day_Name'].isin(['Saturday', 'Sunday'])
        df_clean['Month_Name'] = df_clean['Date'].dt.strftime('%B')
        df_clean['Quarter'] = df_clean['Date'].dt.quarter
        
        print("Data cleaning completed successfully!")
        return df_clean
    
    @staticmethod
    def validate_data(df):
        """Validate data quality and return comprehensive report"""
        
        validation_report = {
            'Total_Records': f"{len(df):,}",
            'Date_Range': f"{df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}",
            'Unique_Diseases': df['Disease'].nunique(),
            'Unique_States': df['State'].nunique(),
            'Missing_Values': int(df.isnull().sum().sum()),
            'Duplicate_Rows': df.duplicated().sum(),
            'Negative_Values': int((df.select_dtypes(include=[np.number]) < 0).sum().sum()),
            'Total_Cases': f"{df['Incidence'].sum():,}",
            'Avg_Daily_Cases': f"{df.groupby('Date')['Incidence'].sum().mean():.0f}",
            'Data_Completeness': f"{(1 - df.isnull().sum().sum() / (df.shape[0] * df.shape[1])) * 100:.1f}%"
        }
        
        return validation_report