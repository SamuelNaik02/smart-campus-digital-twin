"""
Streamlit Dashboard for Smart Campus Digital Twin

Run with: streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.simulation import (
    simulate_energy_consumption,
    aggregate_simulation_results,
    load_buildings_data,
    load_energy_data
)
from src.prediction import predict_future_consumption
from src.scenarios import (
    run_occupancy_increase_scenario,
    run_energy_efficiency_scenario,
    run_climate_change_scenario
)

# Page configuration
st.set_page_config(
    page_title="Smart Campus Digital Twin",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items=None
)

# Set theme to light mode for better visibility
try:
    st.markdown("""
        <style>
        /* Force light theme */
        .stApp {
            background-color: #fafafa;
        }
        </style>
    """, unsafe_allow_html=True)
except:
    pass

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    /* Improve metric visibility */
    [data-testid="stMetricValue"] {
        color: #000000 !important;
        font-size: 2.5rem !important;
        font-weight: bold !important;
    }
    [data-testid="stMetricLabel"] {
        color: #333333 !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
    }
    /* Ensure background is visible */
    [data-testid="stMetric"] {
        background-color: #ffffff !important;
        padding: 1.5rem !important;
        border-radius: 0.5rem !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.15) !important;
        border: 2px solid #e0e0e0 !important;
    }
    /* Make sure text is visible in metric containers */
    div[data-testid="stMetricContainer"] {
        background-color: #ffffff !important;
    }
    /* Fix tooltip visibility */
    [data-testid="stTooltip"] {
        background-color: #333333 !important;
        color: #ffffff !important;
    }
    /* Fix hover states */
    [data-testid="stMetric"]:hover {
        border-color: #1f77b4 !important;
        box-shadow: 0 4px 12px rgba(31, 119, 180, 0.2) !important;
    }
    /* Ensure help text is visible */
    .stTooltipIcon {
        color: #666666 !important;
    }
    /* Fix any white text on hover */
    *:hover {
        color: inherit !important;
    }
    /* Fix data tables hover */
    .dataframe tbody tr:hover {
        background-color: #f0f0f0 !important;
    }
    /* Ensure all text is visible */
    body, .stApp {
        color: #262730 !important;
    }
    /* Fix Streamlit tooltip styling */
    .css-1d391kg {
        background-color: #333333 !important;
        color: #ffffff !important;
    }
    /* Default: black text on light backgrounds */
    body, .stApp, .main, .block-container {
        color: #262730 !important;
        background-color: #fafafa !important;
    }
    /* All text elements default to dark */
    p, span, label, h1, h2, h3, h4, h5, h6, div {
        color: #262730 !important;
    }
    /* White backgrounds explicitly get black text */
    [style*="background-color: white"],
    [style*="background-color: #ffffff"],
    [style*="background-color: #fff"],
    [style*="background-color: rgb(255, 255, 255)"] {
        color: #000000 !important;
    }
    [style*="background-color: white"] *,
    [style*="background-color: #ffffff"] *,
    [style*="background-color: #fff"] * {
        color: #000000 !important;
    }
    /* Dark backgrounds get white text */
    [style*="background-color: black"],
    [style*="background-color: #000000"],
    [style*="background-color: #333"],
    [style*="background-color: #333333"],
    [style*="background-color: rgb(0, 0, 0)"],
    [style*="background-color: rgb(51, 51, 51)"] {
        color: #ffffff !important;
    }
    [style*="background-color: black"] *,
    [style*="background-color: #000000"] *,
    [style*="background-color: #333"] *,
    [style*="background-color: #333333"] * {
        color: #ffffff !important;
    }
    /* Ensure Streamlit widgets have proper text */
    .stSelectbox label, .stSlider label, .stButton label {
        color: #262730 !important;
    }
    /* Fix any white text that should be dark */
    .stMarkdown, .stText {
        color: #262730 !important;
    }
    /* Tables */
    table, .dataframe, .dataframe td, .dataframe th {
        color: #262730 !important;
        background-color: #ffffff !important;
    }
    /* Ensure headers are visible */
    h1, h2, h3, h4, h5, h6 {
        color: #262730 !important;
    }
    /* Fix sidebar text */
    .css-1d391kg, .css-1lcbmhc {
        color: #262730 !important;
    }
    /* Ensure main content area has proper text */
    .main .block-container {
        color: #262730 !important;
    }
    .main .block-container p,
    .main .block-container span,
    .main .block-container div:not([class*="plotly"]) {
        color: #262730 !important;
    }
    /* Charts container */
    .js-plotly-plot {
        background-color: #ffffff !important;
    }
    /* Sidebar - comprehensive text visibility fix */
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] * {
        color: #262730 !important;
    }
    /* Sidebar background */
    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
    }
    /* Sidebar headers */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] h5,
    section[data-testid="stSidebar"] h6 {
        color: #262730 !important;
        font-weight: bold !important;
    }
    /* Sidebar text elements */
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] button {
        color: #262730 !important;
    }
    /* Sidebar markdown/text content */
    section[data-testid="stSidebar"] .stMarkdown,
    section[data-testid="stSidebar"] .stMarkdown * {
        color: #262730 !important;
    }
    /* Sidebar widgets - selectbox styling (blue background) */
    section[data-testid="stSidebar"] [data-baseweb="select"],
    section[data-testid="stSidebar"] [data-baseweb="select"] > div,
    section[data-testid="stSidebar"] [data-baseweb="select"] > div[role="button"] {
        background-color: #1f77b4 !important;
        color: #ffffff !important;
        border-color: #1f77b4 !important;
    }
    /* Selectbox inner elements */
    section[data-testid="stSidebar"] [data-baseweb="select"] *,
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"],
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] *,
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] > div,
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] > div > div {
        color: #ffffff !important;
        background-color: #1f77b4 !important;
    }
    /* Selectbox text and dropdown arrow */
    section[data-testid="stSidebar"] [data-baseweb="select"] span,
    section[data-testid="stSidebar"] [data-baseweb="select"] div[role="button"],
    section[data-testid="stSidebar"] [data-baseweb="select"] div[role="button"] span,
    section[data-testid="stSidebar"] [data-baseweb="select"] svg,
    section[data-testid="stSidebar"] [data-baseweb="select"] path {
        color: #ffffff !important;
        fill: #ffffff !important;
        stroke: #ffffff !important;
    }
    /* Selectbox hover state */
    section[data-testid="stSidebar"] [data-baseweb="select"]:hover,
    section[data-testid="stSidebar"] [data-baseweb="select"]:hover > div {
        background-color: #1a5f8f !important;
        border-color: #1a5f8f !important;
    }
    /* More aggressive selectbox styling - target all possible select containers */
    section[data-testid="stSidebar"] .stSelectbox > div,
    section[data-testid="stSidebar"] .stSelectbox > div > div,
    section[data-testid="stSidebar"] .stSelectbox [class*="select"],
    section[data-testid="stSidebar"] div[data-baseweb="select"] {
        background-color: #1f77b4 !important;
    }
    section[data-testid="stSidebar"] .stSelectbox > div *,
    section[data-testid="stSidebar"] .stSelectbox > div > div * {
        color: #ffffff !important;
    }
    /* Dropdown menu/popup styling - make it blue with white text */
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="menu"],
    [data-baseweb="menu"] ul,
    [data-baseweb="menu"] li,
    div[role="listbox"],
    div[role="option"],
    [data-baseweb="select"] + div,
    section[data-testid="stSidebar"] [data-baseweb="popover"],
    section[data-testid="stSidebar"] [data-baseweb="popover"] * {
        background-color: #1f77b4 !important;
        color: #ffffff !important;
    }
    /* Dropdown menu items */
    [data-baseweb="menu"] li,
    [data-baseweb="menu"] li > div,
    div[role="option"],
    div[role="option"] > div {
        background-color: #1f77b4 !important;
        color: #ffffff !important;
    }
    /* Hover state for dropdown items */
    [data-baseweb="menu"] li:hover,
    [data-baseweb="menu"] li:hover > div,
    div[role="option"]:hover,
    div[role="option"]:hover > div {
        background-color: #1a5f8f !important;
        color: #ffffff !important;
    }
    /* Selected/highlighted dropdown item */
    [data-baseweb="menu"] li[aria-selected="true"],
    [data-baseweb="menu"] li[aria-selected="true"] > div,
    div[role="option"][aria-selected="true"],
    div[role="option"][aria-selected="true"] > div {
        background-color: #154a73 !important;
        color: #ffffff !important;
    }
    /* Dropdown text content */
    [data-baseweb="menu"] li span,
    [data-baseweb="menu"] li div,
    div[role="option"] span,
    div[role="option"] div {
        color: #ffffff !important;
    }
    /* Additional dropdown styling - catch all BaseWeb menu elements */
    div[data-baseweb="popover"] [data-baseweb="menu"],
    div[data-baseweb="popover"] [data-baseweb="menu"] ul,
    div[data-baseweb="popover"] [data-baseweb="menu"] li,
    ul[role="listbox"],
    ul[role="listbox"] li,
    ul[role="listbox"] li > div {
        background-color: #1f77b4 !important;
        color: #ffffff !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li:hover > div {
        background-color: #1a5f8f !important;
    }
    ul[role="listbox"] li[aria-selected="true"],
    ul[role="listbox"] li[aria-selected="true"] > div {
        background-color: #154a73 !important;
    }
    /* Ensure all text in dropdown is white */
    div[data-baseweb="popover"] *,
    ul[role="listbox"] *,
    [data-baseweb="menu"] * {
        color: #ffffff !important;
    }
    /* Slider labels */
    section[data-testid="stSidebar"] .stSlider,
    section[data-testid="stSidebar"] .stSlider *,
    section[data-testid="stSidebar"] .stSlider label {
        color: #262730 !important;
    }
    /* Other sidebar labels */
    section[data-testid="stSidebar"] label:not(.stSlider label) {
        color: #262730 !important;
    }
    /* Sidebar buttons */
    section[data-testid="stSidebar"] button,
    section[data-testid="stSidebar"] .stButton button {
        color: #ffffff !important;
        background-color: #1f77b4 !important;
    }
    section[data-testid="stSidebar"] .stButton button:hover {
        background-color: #1a5f8f !important;
    }
    /* Sidebar divider */
    section[data-testid="stSidebar"] hr {
        border-color: #e0e0e0 !important;
    }
    /* Ensure readable text in all Streamlit elements */
    .element-container {
        color: #262730 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🏢 Smart Campus Digital Twin</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Energy Management System - Real-time Simulation & Analysis</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    
    st.subheader("Run Simulation")
    if st.button("🚀 Run Complete Analysis", type="primary", use_container_width=True):
        st.session_state.run_simulation = True
    
    st.divider()
    
    st.subheader("What-If Scenarios")
    scenario_type = st.selectbox(
        "Select Scenario Type",
        ["Occupancy Increase", "Energy Efficiency", "Climate Change"]
    )
    
    if scenario_type == "Occupancy Increase":
        occupancy_increase = st.slider("Occupancy Increase (%)", 0, 50, 20)
        scenario_params = {"type": "occupancy", "value": occupancy_increase / 100}
    elif scenario_type == "Energy Efficiency":
        efficiency_gain = st.slider("Base Load Reduction (%)", 0, 30, 10)
        scenario_params = {"type": "efficiency", "value": efficiency_gain / 100}
    else:  # Climate Change
        temp_increase = st.slider("Temperature Increase (°C)", 0, 10, 5)
        scenario_params = {"type": "climate", "value": temp_increase}
    
    if st.button("📊 Run Scenario", use_container_width=True):
        st.session_state.run_scenario = True
        st.session_state.scenario_params = scenario_params

# Main content
if 'run_simulation' not in st.session_state:
    st.session_state.run_simulation = False
if 'run_scenario' not in st.session_state:
    st.session_state.run_scenario = False

# Run simulation
if st.session_state.run_simulation or 'simulation_results' not in st.session_state:
    with st.spinner("🔄 Running energy consumption simulation..."):
        # Run simulation
        simulation_results = simulate_energy_consumption()
        aggregated = aggregate_simulation_results(simulation_results)
        
        # Generate predictions
        predictions = predict_future_consumption(simulation_results, days_ahead=7)
        
        # Store in session state
        st.session_state.simulation_results = simulation_results
        st.session_state.aggregated = aggregated
        st.session_state.predictions = predictions
        st.session_state.buildings_df = load_buildings_data()
        st.session_state.energy_df = load_energy_data()
        
        st.success("✅ Simulation completed successfully!")

# Display results
if 'simulation_results' in st.session_state:
    sim_results = st.session_state.simulation_results
    aggregated = st.session_state.aggregated
    predictions = st.session_state.predictions
    
    # Key Metrics
    st.markdown("### 📊 Key Metrics")
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    
    total_energy = sim_results['energy_consumption'].sum()
    avg_daily = sim_results['energy_consumption'].mean()
    num_buildings = sim_results['building_id'].nunique()
    num_days = sim_results['day'].nunique()
    
    with col1:
        st.metric(
            label="Total Energy Consumption", 
            value=f"{total_energy:,.0f} kWh",
            help="Total energy consumed across all buildings"
        )
    with col2:
        st.metric(
            label="Average Daily Consumption", 
            value=f"{avg_daily:,.0f} kWh/day",
            help="Average daily energy consumption"
        )
    with col3:
        st.metric(
            label="Number of Buildings", 
            value=str(num_buildings),
            help="Total buildings in the campus"
        )
    with col4:
        st.metric(
            label="Analysis Period", 
            value=f"{num_days} days",
            help="Number of days analyzed"
        )
    
    st.divider()
    
    # Charts Section
    st.header("📈 Energy Consumption Analysis")
    
    # Tab layout for different views
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📅 Over Time", 
        "🏢 By Building", 
        "🏛️ By Type", 
        "🔮 Forecast", 
        "📋 Data Tables"
    ])
    
    with tab1:
        st.subheader("Daily Energy Consumption Trend")
        
        # Daily totals chart
        daily_totals = aggregated['daily_totals']
        fig = px.line(
            daily_totals, 
            x='day', 
            y='total_energy_kwh',
            markers=True,
            title="Total Campus Energy Consumption Over Time",
            labels={'day': 'Date', 'total_energy_kwh': 'Energy Consumption (kWh)'}
        )
        fig.update_traces(line_color='#1f77b4', line_width=3, marker_size=8)
        fig.update_layout(
            height=500,
            hovermode='x unified',
            template='plotly_white'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Show daily breakdown
        with st.expander("📊 View Daily Breakdown"):
            st.dataframe(daily_totals, use_container_width=True)
    
    with tab2:
        st.subheader("Energy Consumption by Building")
        
        # Building comparison chart
        building_totals = aggregated['building_totals']
        building_totals = building_totals.sort_values('total_energy_kwh', ascending=True)
        
        fig = px.bar(
            building_totals,
            x='total_energy_kwh',
            y='building_id',
            orientation='h',
            title="Total Energy Consumption by Building",
            labels={'total_energy_kwh': 'Total Energy (kWh)', 'building_id': 'Building ID'},
            color='total_energy_kwh',
            color_continuous_scale='Blues'
        )
        fig.update_layout(height=500, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
        
        # Time series for each building
        st.subheader("Building Energy Trends")
        selected_buildings = st.multiselect(
            "Select buildings to compare",
            options=sim_results['building_id'].unique(),
            default=sim_results['building_id'].unique()[:3]
        )
        
        if selected_buildings:
            filtered_data = sim_results[sim_results['building_id'].isin(selected_buildings)]
            fig = px.line(
                filtered_data,
                x='day',
                y='energy_consumption',
                color='building_id',
                markers=True,
                title="Energy Consumption Trend by Building",
                labels={'day': 'Date', 'energy_consumption': 'Energy (kWh)', 'building_id': 'Building'}
            )
            fig.update_layout(height=500, template='plotly_white')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Energy Consumption by Building Type")
        
        building_type_avg = aggregated['building_type_avg']
        building_type_avg = building_type_avg.sort_values('avg_energy_kwh', ascending=True)
        
        fig = px.bar(
            building_type_avg,
            x='building_type',
            y='avg_energy_kwh',
            title="Average Energy Consumption by Building Type",
            labels={'avg_energy_kwh': 'Average Energy (kWh/day)', 'building_type': 'Building Type'},
            color='avg_energy_kwh',
            color_continuous_scale='Greens'
        )
        fig.update_layout(height=500, template='plotly_white', xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
        
        # Pie chart
        st.subheader("Energy Distribution by Type")
        fig = px.pie(
            building_type_avg,
            values='avg_energy_kwh',
            names='building_type',
            title="Proportion of Energy Consumption by Building Type"
        )
        fig.update_layout(height=400, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.subheader("🔮 Energy Consumption Forecast")
        
        # Combine historical and predicted
        historical_daily = aggregated['daily_totals']
        predictions_daily = predictions.groupby('day')['predicted_energy_consumption'].sum().reset_index()
        predictions_daily.columns = ['day', 'total_energy_kwh']
        
        # Create combined chart
        fig = go.Figure()
        
        # Historical data
        fig.add_trace(go.Scatter(
            x=historical_daily['day'],
            y=historical_daily['total_energy_kwh'],
            mode='lines+markers',
            name='Historical/Simulated',
            line=dict(color='#1f77b4', width=3),
            marker=dict(size=8)
        ))
        
        # Predictions
        fig.add_trace(go.Scatter(
            x=predictions_daily['day'],
            y=predictions_daily['total_energy_kwh'],
            mode='lines+markers',
            name='Predicted',
            line=dict(color='#ff7f0e', width=3, dash='dash'),
            marker=dict(size=8, symbol='diamond')
        ))
        
        # Add vertical line using add_shape instead to avoid timestamp issues
        last_historical = historical_daily['day'].max()
        fig.add_shape(
            type="line",
            x0=last_historical, x1=last_historical,
            y0=0, y1=1,
            yref="paper",
            line=dict(color="gray", width=2, dash="dot"),
        )
        fig.add_annotation(
            x=last_historical,
            y=0.95,
            yref="paper",
            text="Forecast Start",
            showarrow=False,
            bgcolor="white",
            bordercolor="gray",
            borderwidth=1
        )
        
        fig.update_layout(
            title="Energy Consumption Forecast (Next 7 Days)",
            xaxis_title="Date",
            yaxis_title="Energy Consumption (kWh)",
            height=500,
            hovermode='x unified',
            template='plotly_white'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Prediction summary
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Predicted Total (7 days)", f"{predictions_daily['total_energy_kwh'].sum():,.0f} kWh")
        with col2:
            st.metric("Average Predicted Daily", f"{predictions_daily['total_energy_kwh'].mean():,.0f} kWh/day")
    
    with tab5:
        st.subheader("📋 Detailed Data Tables")
        
        table_option = st.selectbox("Select data to view", [
            "Simulation Results",
            "Daily Totals",
            "Building Totals",
            "Building Type Averages",
            "Predictions"
        ])
        
        if table_option == "Simulation Results":
            st.dataframe(sim_results, use_container_width=True)
        elif table_option == "Daily Totals":
            st.dataframe(aggregated['daily_totals'], use_container_width=True)
        elif table_option == "Building Totals":
            st.dataframe(aggregated['building_totals'], use_container_width=True)
        elif table_option == "Building Type Averages":
            st.dataframe(aggregated['building_type_avg'], use_container_width=True)
        else:  # Predictions
            st.dataframe(predictions, use_container_width=True)
    
    st.divider()
    
    # What-If Scenarios Section
    st.header("🎯 What-If Scenario Analysis")
    
    if st.session_state.run_scenario and 'scenario_params' in st.session_state:
        params = st.session_state.scenario_params
        
        with st.spinner("🔄 Running scenario analysis..."):
            if params['type'] == 'occupancy':
                scenario_result = run_occupancy_increase_scenario(
                    sim_results,
                    st.session_state.buildings_df,
                    st.session_state.energy_df,
                    increase_percentage=params['value']
                )
            elif params['type'] == 'efficiency':
                scenario_result = run_energy_efficiency_scenario(
                    sim_results,
                    st.session_state.buildings_df,
                    st.session_state.energy_df,
                    base_load_reduction=params['value']
                )
            else:  # climate
                scenario_result = run_climate_change_scenario(
                    sim_results,
                    st.session_state.buildings_df,
                    st.session_state.energy_df,
                    temperature_increase=params['value']
                )
            
            comparison = scenario_result['comparison']
            
            # Display scenario results
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Original Total",
                    f"{comparison['original_total_kwh']:,.0f} kWh",
                    delta=None
                )
            with col2:
                st.metric(
                    "Scenario Total",
                    f"{comparison['scenario_total_kwh']:,.0f} kWh",
                    delta=f"{comparison['total_difference_kwh']:,.0f} kWh"
                )
            with col3:
                st.metric(
                    "Impact",
                    f"{comparison['percentage_change']:.2f}%",
                    delta=f"{comparison['total_difference_kwh']:,.0f} kWh"
                )
            
            # Scenario comparison chart
            original_daily = aggregated['daily_totals']
            scenario_daily = scenario_result['scenario_results'].groupby('day')['energy_consumption'].sum().reset_index()
            scenario_daily.columns = ['day', 'total_energy_kwh']
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=original_daily['day'],
                y=original_daily['total_energy_kwh'],
                mode='lines+markers',
                name='Original Scenario',
                line=dict(color='#1f77b4', width=3),
                marker=dict(size=8)
            ))
            
            fig.add_trace(go.Scatter(
                x=scenario_daily['day'],
                y=scenario_daily['total_energy_kwh'],
                mode='lines+markers',
                name=scenario_result['scenario_name'],
                line=dict(color='#ff7f0e', width=3),
                marker=dict(size=8)
            ))
            
            fig.update_layout(
                title=f"Scenario Comparison: {scenario_result['scenario_name']}",
                xaxis_title="Date",
                yaxis_title="Energy Consumption (kWh)",
                height=500,
                hovermode='x unified',
                template='plotly_white'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Per-building impact
            with st.expander("📊 View Per-Building Impact"):
                st.dataframe(comparison['building_comparison'], use_container_width=True)
            
            st.session_state.run_scenario = False
    else:
        st.info("👈 Use the sidebar to configure and run a what-if scenario")
    
    st.divider()
    
    # About Section
    with st.expander("ℹ️ About This Project"):
        st.markdown("""
        ### Smart Campus Digital Twin - Energy Management System
        
        This dashboard provides a comprehensive view of energy consumption across campus buildings.
        
        **Key Features:**
        - 📊 Real-time energy simulation and analysis
        - 🔮 Future consumption predictions
        - 🎯 What-if scenario analysis
        - 📈 Interactive visualizations
        
        **Technology Stack:**
        - Python with Digital Twin architecture
        - Pandas for data processing
        - Plotly for interactive visualizations
        - Streamlit for web interface
        
        **Use Cases:**
        - Energy optimization planning
        - Sustainability reporting
        - Budget forecasting
        - Capacity planning
        """)

