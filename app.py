import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data import DiseaseDataGenerator, DataCleaner
from visualization import CustomStyles

class DiseaseTrendDashboard:
    """Main dashboard class for Disease Trend Explorer"""
    
    def __init__(self):
        self.df = None
        CustomStyles.apply_custom_css()
        
    def display_header(self):
        """Display dashboard header"""
        st.markdown("""
        <div class="main-header">
            <h1>🦠 Disease Trend Explorer</h1>
            <p>Real-time Disease Surveillance Dashboard for India</p>
        </div>
        """, unsafe_allow_html=True)
    
    def display_sidebar_filters(self, df):
        """Display and apply sidebar filters"""
        st.sidebar.header("🔍 Filters")
        
        # Date range filter
        min_date = df['Date'].min()
        max_date = df['Date'].max()
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=[min_date, max_date],
            min_value=min_date,
            max_value=max_date
        )
        
        if len(date_range) == 2:
            mask = (df['Date'] >= pd.to_datetime(date_range[0])) & \
                   (df['Date'] <= pd.to_datetime(date_range[1]))
            filtered_df = df[mask].copy()
        else:
            filtered_df = df.copy()
        
        # Disease filter
        diseases = st.sidebar.multiselect(
            "Select Diseases",
            options=sorted(df['Disease'].unique()),
            default=list(df['Disease'].unique())[:5]
        )
        if diseases:
            filtered_df = filtered_df[filtered_df['Disease'].isin(diseases)]
        
        # State filter
        states = st.sidebar.multiselect(
            "Select States",
            options=sorted(df['State'].unique()),
            default=list(df['State'].unique())[:3]
        )
        if states:
            filtered_df = filtered_df[filtered_df['State'].isin(states)]
        
        return filtered_df
    
    def display_key_metrics(self, df):
        """Display key metric cards"""
        col1, col2, col3, col4 = st.columns(4)
        
        total_cases = df['Incidence'].sum()
        avg_daily_cases = df.groupby('Date')['Incidence'].sum().mean()
        high_risk_disease = df.groupby('Disease')['Incidence'].sum().idxmax()
        high_risk_state = df.groupby('State')['Incidence'].sum().idxmax()
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>📊 Total Cases</h3>
                <div class="value">{total_cases:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>📈 Avg Daily Cases</h3>
                <div class="value">{avg_daily_cases:.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h3>⚠️ Highest Risk Disease</h3>
                <div class="value">{high_risk_disease}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h3>📍 Highest Risk State</h3>
                <div class="value">{high_risk_state}</div>
            </div>
            """, unsafe_allow_html=True)
    
    def display_time_series(self, df):
        """Display time series plot"""
        st.subheader("📈 Disease Trends Over Time")
        
        daily_cases = df.groupby(['Date', 'Disease'])['Incidence'].sum().reset_index()
        
        fig = px.line(daily_cases, x='Date', y='Incidence', color='Disease',
                     title="Daily Disease Incidence Trends",
                     labels={'Incidence': 'Number of Cases', 'Date': 'Date'},
                     template="plotly_white")
        
        fig.update_layout(
            hovermode='x unified',
            height=500,
            title_font_size=20,
            legend_title_font_size=12
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def display_state_analysis(self, df):
        """Display state-wise analysis"""
        st.subheader("📍 Geographic Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            state_cases = df.groupby('State')['Incidence'].sum().sort_values(ascending=True)
            fig = px.bar(x=state_cases.values, y=state_cases.index,
                        orientation='h', 
                        title="Total Cases by State",
                        labels={'x': 'Number of Cases', 'y': 'State'},
                        color=state_cases.values,
                        color_continuous_scale='Viridis',
                        template="plotly_white")
            
            fig.update_layout(height=500, title_font_size=16)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            disease_cases = df.groupby('Disease')['Incidence'].sum().sort_values(ascending=True)
            fig = px.bar(x=disease_cases.values, y=disease_cases.index,
                        orientation='h',
                        title="Total Cases by Disease",
                        labels={'x': 'Number of Cases', 'y': 'Disease'},
                        color=disease_cases.values,
                        color_continuous_scale='Plasma',
                        template="plotly_white")
            
            fig.update_layout(height=500, title_font_size=16)
            st.plotly_chart(fig, use_container_width=True)
    
    def display_demographic_analysis(self, df):
        """Display demographic analysis"""
        st.subheader("👥 Demographic Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Age group columns
            age_cols = [col for col in df.columns if col.startswith('Age_')]
            age_totals = df[age_cols].sum()
            
            # Clean age labels for display
            age_labels = [col.replace('Age_', '').replace('_', '-').replace('plus', '+') 
                         for col in age_cols]
            
            fig = px.bar(x=age_labels, y=age_totals.values,
                        title="Cases by Age Group",
                        labels={'x': 'Age Group', 'y': 'Number of Cases'},
                        color=age_totals.values,
                        color_continuous_scale='Plasma',
                        template="plotly_white")
            
            fig.update_layout(height=400, title_font_size=16)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Gender columns
            gender_cols = ['Male', 'Female', 'Other']
            if all(col in df.columns for col in gender_cols):
                gender_totals = df[gender_cols].sum()
                
                fig = px.pie(values=gender_totals.values, names=gender_totals.index,
                            title="Cases by Gender",
                            template="plotly_white",
                            color_discrete_sequence=px.colors.sequential.Blues_r)
                
                fig.update_layout(height=400, title_font_size=16)
                st.plotly_chart(fig, use_container_width=True)
    
    def display_severity_analysis(self, df):
        """Display severity analysis"""
        st.subheader("⚠️ Severity Analysis")
        
        severity_cols = ['Mild', 'Moderate', 'Severe', 'Critical']
        severity_totals = df[severity_cols].sum()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.bar(x=severity_cols, y=severity_totals.values,
                        title="Case Severity Distribution",
                        labels={'x': 'Severity Level', 'y': 'Number of Cases'},
                        color=severity_cols,
                        color_discrete_sequence=px.colors.sequential.Reds_r,
                        template="plotly_white")
            
            fig.update_layout(height=400, title_font_size=16)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            severity_by_disease = df.groupby('Disease')[severity_cols].sum()
            fig = px.bar(severity_by_disease, 
                        title="Severity by Disease",
                        labels={'value': 'Number of Cases', 'variable': 'Severity'},
                        barmode='group',
                        template="plotly_white")
            
            fig.update_layout(height=400, title_font_size=16)
            st.plotly_chart(fig, use_container_width=True)
    
    def display_seasonal_analysis(self, df):
        """Display seasonal pattern analysis"""
        st.subheader("🌦️ Seasonal Pattern Analysis")
        
        seasonal_cases = df.groupby(['Season', 'Disease'])['Incidence'].sum().reset_index()
        
        fig = px.bar(seasonal_cases, x='Season', y='Incidence', color='Disease',
                    title="Disease Cases by Season",
                    barmode='group',
                    template="plotly_white")
        
        fig.update_layout(height=500, title_font_size=20, legend_title_font_size=12)
        st.plotly_chart(fig, use_container_width=True)
    
    def display_data_table(self, df):
        """Display data table with option to show/hide"""
        st.subheader("📊 Detailed Data View")
        
        show_data = st.checkbox("Show detailed data table")
        if show_data:
            # Select relevant columns for display
            display_cols = ['Date', 'State', 'Disease', 'Incidence', 
                          'Male', 'Female', 'Other', 'Season',
                          'Mild', 'Moderate', 'Severe', 'Critical']
            
            # Only include columns that exist
            display_cols = [col for col in display_cols if col in df.columns]
            display_df = df[display_cols].sort_values('Date', ascending=False).head(100)
            st.dataframe(display_df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download Full Data (CSV)",
                data=csv,
                file_name=f"disease_trend_data_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    
    def run(self):
        """Main function to run the dashboard"""
        
        self.display_header()
        
        # Sidebar for data generation
        st.sidebar.markdown("### 📊 Data Generation")
        
        years = st.sidebar.slider("Select number of years of data", 1, 3, 2)
        
        if st.sidebar.button("🔄 Generate New Data", use_container_width=True):
            with st.spinner("Generating synthetic disease data..."):
                generator = DiseaseDataGenerator()
                raw_data = generator.generate_disease_data(years=years)
                
                cleaner = DataCleaner()
                cleaned_data = cleaner.clean_data(raw_data)
                validation_report = cleaner.validate_data(cleaned_data)
                
                st.session_state['data'] = cleaned_data
                st.session_state['validation'] = validation_report
                
                st.sidebar.success(f"✅ Data generated! Total records: {len(cleaned_data):,}")
        
        # Display dashboard if data exists
        if 'data' in st.session_state:
            # Show validation report in sidebar
            with st.sidebar.expander("📋 Data Quality Report"):
                for key, value in st.session_state['validation'].items():
                    st.metric(key, value)
            
            # Apply filters
            filtered_df = self.display_sidebar_filters(st.session_state['data'])
            
            if len(filtered_df) > 0:
                # Display all sections
                self.display_key_metrics(filtered_df)
                st.markdown("---")
                self.display_time_series(filtered_df)
                st.markdown("---")
                self.display_state_analysis(filtered_df)
                st.markdown("---")
                self.display_demographic_analysis(filtered_df)
                st.markdown("---")
                self.display_severity_analysis(filtered_df)
                st.markdown("---")
                self.display_seasonal_analysis(filtered_df)
                st.markdown("---")
                self.display_data_table(filtered_df)
                
                # Footer
                st.markdown("""
                <div class="footer">
                    <p>Disease Trend Explorer | Data updated in real-time | Source: Synthetic Disease Surveillance Data</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning("No data available for selected filters. Please adjust your selection.")
        else:
            st.info("👈 Click 'Generate New Data' in the sidebar to start exploring disease trends in India!")
            
            # Show feature list
            st.markdown("""
            ### 🎯 Features of Disease Trend Explorer:
            
            - **Real-time Disease Surveillance**: Track disease incidence across Indian states
            - **Demographic Analysis**: Age and gender distribution of cases
            - **Severity Tracking**: Monitor mild, moderate, severe, and critical cases
            - **Seasonal Patterns**: Analyze monsoon vs dry season disease patterns
            - **Interactive Filters**: Filter by date, disease, and state
            - **Data Export**: Download filtered data for further analysis
            
            ### 🦠 Diseases Tracked:
            Dengue, Malaria, Typhoid, Chikungunya, COVID-19, Tuberculosis, 
            Hepatitis A, Cholera, Japanese Encephalitis, Influenza, Pneumonia, and more!
            
            ### 📍 States Covered:
            All major Indian states including Maharashtra, Delhi, Karnataka, 
            Tamil Nadu, Uttar Pradesh, West Bengal, and more!
            """)

def main():
    """Main entry point"""
    dashboard = DiseaseTrendDashboard()
    dashboard.run()

if __name__ == "__main__":
    main()