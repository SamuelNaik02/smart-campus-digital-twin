"""
Prediction Module for Smart Campus Energy System

This module implements simple prediction logic using averages and trends,
without requiring complex machine learning libraries.
"""

import pandas as pd
from typing import Dict, List


def predict_future_consumption(simulation_df: pd.DataFrame, days_ahead: int = 7) -> pd.DataFrame:
    """
    Predict future energy consumption using simple averaging and trend analysis.
    
    This function uses a beginner-friendly approach:
    1. Calculate average daily consumption per building
    2. Identify trend (increasing/decreasing) from recent days
    3. Apply trend to average for future predictions
    
    Args:
        simulation_df (pd.DataFrame): Historical simulation data
        days_ahead (int): Number of days to predict into the future
        
    Returns:
        pd.DataFrame: Predicted energy consumption with columns:
                     day, building_id, predicted_energy_consumption
    """
    # Sort by day to ensure proper ordering
    df = simulation_df.copy()
    df = df.sort_values('day')
    
    # Calculate average daily consumption per building
    avg_consumption = df.groupby('building_id')['energy_consumption'].mean()
    
    # Calculate trend (simple linear trend: recent vs older average)
    last_date = df['day'].max()
    
    # Recent days (last 3 days)
    recent_df = df[df['day'] >= (last_date - pd.Timedelta(days=3))]
    recent_avg = recent_df.groupby('building_id')['energy_consumption'].mean()
    
    # Older days (before recent)
    older_df = df[df['day'] < (last_date - pd.Timedelta(days=3))]
    older_avg = older_df.groupby('building_id')['energy_consumption'].mean()
    
    # Calculate trend factor (how much is consumption changing)
    trend_factor = (recent_avg / older_avg).fillna(1.0)  # Default to 1.0 if no older data
    
    # Generate future dates
    last_day = last_date
    future_dates = pd.date_range(start=last_day + pd.Timedelta(days=1), periods=days_ahead, freq='D')
    
    # Get unique building IDs
    building_ids = df['building_id'].unique()
    
    # Generate predictions
    predictions = []
    for building_id in building_ids:
        base_prediction = avg_consumption[building_id]
        trend = trend_factor.get(building_id, 1.0)
        
        for i, future_date in enumerate(future_dates):
            # Apply trend factor (assume trend continues)
            predicted_energy = base_prediction * (trend ** (i + 1))
            predictions.append({
                'day': future_date,
                'building_id': building_id,
                'predicted_energy_consumption': round(predicted_energy, 2)
            })
    
    predictions_df = pd.DataFrame(predictions)
    return predictions_df


def predict_building_consumption(simulation_df: pd.DataFrame, building_id: str, 
                                 days_ahead: int = 7) -> pd.DataFrame:
    """
    Predict energy consumption for a specific building.
    
    Args:
        simulation_df (pd.DataFrame): Historical simulation data
        building_id (str): ID of the building to predict
        days_ahead (int): Number of days to predict
        
    Returns:
        pd.DataFrame: Predicted consumption for the specified building
    """
    # Filter data for specific building
    building_df = simulation_df[simulation_df['building_id'] == building_id].copy()
    
    if building_df.empty:
        raise ValueError(f"Building {building_id} not found in simulation data")
    
    # Use simple moving average approach
    building_df = building_df.sort_values('day')
    avg_consumption = building_df['energy_consumption'].mean()
    
    # Generate future dates
    last_date = building_df['day'].max()
    future_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), 
                                  periods=days_ahead, freq='D')
    
    # Predict using average (simple approach)
    predictions = []
    for future_date in future_dates:
        predictions.append({
            'day': future_date,
            'building_id': building_id,
            'predicted_energy_consumption': round(avg_consumption, 2)
        })
    
    predictions_df = pd.DataFrame(predictions)
    return predictions_df


def compare_predictions_to_actual(predictions_df: pd.DataFrame, 
                                  actual_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compare predicted vs actual energy consumption (for validation).
    
    Args:
        predictions_df (pd.DataFrame): Predicted consumption
        actual_df (pd.DataFrame): Actual consumption data
        
    Returns:
        pd.DataFrame: Comparison DataFrame with predictions and actuals
    """
    # Merge predictions with actual data
    comparison = predictions_df.merge(
        actual_df,
        on=['day', 'building_id'],
        how='left',
        suffixes=('_predicted', '_actual')
    )
    
    # Calculate error
    comparison['error'] = comparison['predicted_energy_consumption'] - comparison['energy_consumption']
    comparison['error_percentage'] = (
        (comparison['error'] / comparison['energy_consumption']) * 100
    ).round(2)
    
    return comparison

