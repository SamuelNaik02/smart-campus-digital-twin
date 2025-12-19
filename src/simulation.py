"""
Simulation Module for Smart Campus Energy System

This module handles the simulation of energy consumption across all buildings
using pandas for data processing and the Digital Twin Building classes.
"""

import pandas as pd
from pathlib import Path
from typing import List, Dict
from .digital_twin import Building


def load_buildings_data(data_dir: str = "data") -> pd.DataFrame:
    """
    Load building data from CSV file.
    
    Args:
        data_dir (str): Directory containing the buildings.csv file
        
    Returns:
        pd.DataFrame: DataFrame containing building information
    """
    data_path = Path(data_dir) / "buildings.csv"
    buildings_df = pd.read_csv(data_path)
    return buildings_df


def load_energy_data(data_dir: str = "data") -> pd.DataFrame:
    """
    Load historical energy usage data from CSV file.
    
    Args:
        data_dir (str): Directory containing the energy_usage.csv file
        
    Returns:
        pd.DataFrame: DataFrame containing daily energy usage data
    """
    data_path = Path(data_dir) / "energy_usage.csv"
    energy_df = pd.read_csv(data_path)
    # Convert day column to datetime
    energy_df['day'] = pd.to_datetime(energy_df['day'])
    return energy_df


def create_building_twins(buildings_df: pd.DataFrame) -> Dict[str, Building]:
    """
    Create Digital Twin instances for each building.
    
    Args:
        buildings_df (pd.DataFrame): DataFrame containing building data
        
    Returns:
        dict: Dictionary mapping building_id to Building objects
    """
    building_twins = {}
    
    for _, row in buildings_df.iterrows():
        building = Building(
            building_id=row['building_id'],
            building_type=row['building_type'],
            area_sqft=row['area_sqft'],
            occupancy=row['occupancy'],
            base_load=row['base_load']
        )
        building_twins[row['building_id']] = building
    
    return building_twins


def simulate_energy_consumption(data_dir: str = "data") -> pd.DataFrame:
    """
    Run the energy consumption simulation for all buildings.
    
    This function:
    1. Loads building and energy usage data
    2. Creates Digital Twin instances for each building
    3. Calculates energy consumption for each day
    4. Aggregates results using pandas
    
    Args:
        data_dir (str): Directory containing data files
        
    Returns:
        pd.DataFrame: DataFrame with columns: day, building_id, temperature, 
                     energy_consumption, building_type
    """
    # Load data
    buildings_df = load_buildings_data(data_dir)
    energy_df = load_energy_data(data_dir)
    
    # Create Digital Twin instances
    building_twins = create_building_twins(buildings_df)
    
    # Calculate energy consumption for each day and building
    results = []
    
    for _, row in energy_df.iterrows():
        building_id = row['building_id']
        temperature = row['temperature']
        day = row['day']
        
        # Get the Digital Twin for this building
        building = building_twins[building_id]
        
        # Calculate energy consumption using the Digital Twin
        energy_consumption = building.calculate_energy_consumption(temperature)
        
        # Store result
        results.append({
            'day': day,
            'building_id': building_id,
            'temperature': temperature,
            'energy_consumption': energy_consumption,
            'building_type': building.building_type
        })
    
    # Create DataFrame from results
    results_df = pd.DataFrame(results)
    
    return results_df


def aggregate_simulation_results(simulation_df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate simulation results using pandas grouping and aggregation.
    
    Provides summary statistics:
    - Daily total energy consumption across all buildings
    - Average energy consumption per building type
    - Total energy consumption per building
    
    Args:
        simulation_df (pd.DataFrame): Simulation results DataFrame
        
    Returns:
        pd.DataFrame: Aggregated results
    """
    # Create a copy to avoid modifying the original
    df = simulation_df.copy()
    
    # Daily total energy consumption
    daily_totals = df.groupby('day')['energy_consumption'].sum().reset_index()
    daily_totals.columns = ['day', 'total_energy_kwh']
    
    # Average energy consumption per building type
    building_type_avg = df.groupby('building_type')['energy_consumption'].mean().reset_index()
    building_type_avg.columns = ['building_type', 'avg_energy_kwh']
    
    # Total energy consumption per building
    building_totals = df.groupby('building_id')['energy_consumption'].sum().reset_index()
    building_totals.columns = ['building_id', 'total_energy_kwh']
    
    return {
        'daily_totals': daily_totals,
        'building_type_avg': building_type_avg,
        'building_totals': building_totals
    }

