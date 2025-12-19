"""
What-If Scenario Engine for Smart Campus Energy System

This module implements a scenario analysis engine that allows users to
simulate "what-if" situations and see their impact on energy consumption.

Examples:
- What if occupancy increases by 20%?
- What if we reduce base load by 10%?
- What if temperature changes by 5 degrees?
"""

import pandas as pd
from typing import Dict, List, Optional
from .digital_twin import Building
from .simulation import load_buildings_data, load_energy_data, create_building_twins


def run_scenario(scenario_name: str, simulation_df: pd.DataFrame,
                 buildings_df: pd.DataFrame, energy_df: pd.DataFrame,
                 occupancy_change: Optional[float] = None,
                 base_load_change: Optional[float] = None,
                 temperature_adjustment: Optional[float] = None) -> pd.DataFrame:
    """
    Run a what-if scenario simulation.
    
    This function modifies building parameters or environmental conditions
    and calculates the resulting energy consumption impact.
    
    Args:
        scenario_name (str): Name/description of the scenario
        simulation_df (pd.DataFrame): Original simulation results
        buildings_df (pd.DataFrame): Building data
        energy_df (pd.DataFrame): Energy usage data (with temperatures)
        occupancy_change (float, optional): Percentage change in occupancy (e.g., 0.2 for +20%)
        base_load_change (float, optional): Percentage change in base load (e.g., -0.1 for -10%)
        temperature_adjustment (float, optional): Temperature change in Celsius (e.g., 5 for +5°C)
        
    Returns:
        pd.DataFrame: Scenario results with energy consumption calculations
    """
    # Create a copy of buildings data for the scenario
    scenario_buildings_df = buildings_df.copy()
    
    # Apply occupancy change if specified
    if occupancy_change is not None:
        scenario_buildings_df['occupancy'] = (
            scenario_buildings_df['occupancy'] * (1 + occupancy_change)
        ).astype(int)
    
    # Apply base load change if specified
    if base_load_change is not None:
        scenario_buildings_df['base_load'] = (
            scenario_buildings_df['base_load'] * (1 + base_load_change)
        )
    
    # Create building twins with modified parameters
    scenario_buildings = create_building_twins(scenario_buildings_df)
    
    # Prepare energy data (apply temperature adjustment if specified)
    scenario_energy_df = energy_df.copy()
    if temperature_adjustment is not None:
        scenario_energy_df['temperature'] = scenario_energy_df['temperature'] + temperature_adjustment
    
    # Calculate energy consumption for the scenario
    results = []
    for _, row in scenario_energy_df.iterrows():
        building_id = row['building_id']
        temperature = row['temperature']
        day = row['day']
        
        building = scenario_buildings[building_id]
        energy_consumption = building.calculate_energy_consumption(temperature)
        
        results.append({
            'day': day,
            'building_id': building_id,
            'temperature': temperature,
            'energy_consumption': energy_consumption,
            'scenario': scenario_name
        })
    
    scenario_results_df = pd.DataFrame(results)
    return scenario_results_df


def compare_scenarios(original_df: pd.DataFrame, scenario_df: pd.DataFrame) -> Dict:
    """
    Compare original scenario with a what-if scenario.
    
    Args:
        original_df (pd.DataFrame): Original simulation results
        scenario_df (pd.DataFrame): Scenario simulation results
        
    Returns:
        dict: Comparison metrics including total difference, percentage change, etc.
    """
    # Calculate total energy consumption for both scenarios
    original_total = original_df['energy_consumption'].sum()
    scenario_total = scenario_df['energy_consumption'].sum()
    
    # Calculate difference
    total_difference = scenario_total - original_total
    percentage_change = (total_difference / original_total) * 100
    
    # Per-building comparison
    original_by_building = original_df.groupby('building_id')['energy_consumption'].sum()
    scenario_by_building = scenario_df.groupby('building_id')['energy_consumption'].sum()
    
    building_comparison = pd.DataFrame({
        'original_total': original_by_building,
        'scenario_total': scenario_by_building,
        'difference': scenario_by_building - original_by_building,
        'percentage_change': ((scenario_by_building - original_by_building) / original_by_building * 100)
    })
    
    return {
        'original_total_kwh': round(original_total, 2),
        'scenario_total_kwh': round(scenario_total, 2),
        'total_difference_kwh': round(total_difference, 2),
        'percentage_change': round(percentage_change, 2),
        'building_comparison': building_comparison
    }


def run_occupancy_increase_scenario(simulation_df: pd.DataFrame,
                                    buildings_df: pd.DataFrame,
                                    energy_df: pd.DataFrame,
                                    increase_percentage: float = 0.2) -> Dict:
    """
    Run a scenario where occupancy increases by a specified percentage.
    
    This is a common what-if scenario: "What if we have 20% more students?"
    
    Args:
        simulation_df (pd.DataFrame): Original simulation results
        buildings_df (pd.DataFrame): Building data
        energy_df (pd.DataFrame): Energy usage data
        increase_percentage (float): Percentage increase (0.2 = 20% increase)
        
    Returns:
        dict: Scenario results and comparison
    """
    scenario_name = f"Occupancy Increase {increase_percentage*100:.0f}%"
    
    scenario_df = run_scenario(
        scenario_name=scenario_name,
        simulation_df=simulation_df,
        buildings_df=buildings_df,
        energy_df=energy_df,
        occupancy_change=increase_percentage
    )
    
    comparison = compare_scenarios(simulation_df, scenario_df)
    
    return {
        'scenario_name': scenario_name,
        'scenario_results': scenario_df,
        'comparison': comparison
    }


def run_energy_efficiency_scenario(simulation_df: pd.DataFrame,
                                   buildings_df: pd.DataFrame,
                                   energy_df: pd.DataFrame,
                                   base_load_reduction: float = 0.1) -> Dict:
    """
    Run a scenario where base load is reduced (energy efficiency improvements).
    
    This simulates: "What if we upgrade HVAC systems to reduce base load by 10%?"
    
    Args:
        simulation_df (pd.DataFrame): Original simulation results
        buildings_df (pd.DataFrame): Building data
        energy_df (pd.DataFrame): Energy usage data
        base_load_reduction (float): Reduction percentage (-0.1 = 10% reduction)
        
    Returns:
        dict: Scenario results and comparison
    """
    scenario_name = f"Energy Efficiency (Base Load -{abs(base_load_reduction)*100:.0f}%)"
    
    scenario_df = run_scenario(
        scenario_name=scenario_name,
        simulation_df=simulation_df,
        buildings_df=buildings_df,
        energy_df=energy_df,
        base_load_change=-abs(base_load_reduction)  # Ensure negative for reduction
    )
    
    comparison = compare_scenarios(simulation_df, scenario_df)
    
    return {
        'scenario_name': scenario_name,
        'scenario_results': scenario_df,
        'comparison': comparison
    }


def run_climate_change_scenario(simulation_df: pd.DataFrame,
                                buildings_df: pd.DataFrame,
                                energy_df: pd.DataFrame,
                                temperature_increase: float = 5.0) -> Dict:
    """
    Run a scenario where average temperature increases (climate change impact).
    
    This simulates: "What if average temperature increases by 5°C due to climate change?"
    
    Args:
        simulation_df (pd.DataFrame): Original simulation results
        buildings_df (pd.DataFrame): Building data
        energy_df (pd.DataFrame): Energy usage data
        temperature_increase (float): Temperature increase in Celsius
        
    Returns:
        dict: Scenario results and comparison
    """
    scenario_name = f"Climate Change (Temperature +{temperature_increase}°C)"
    
    scenario_df = run_scenario(
        scenario_name=scenario_name,
        simulation_df=simulation_df,
        buildings_df=buildings_df,
        energy_df=energy_df,
        temperature_adjustment=temperature_increase
    )
    
    comparison = compare_scenarios(simulation_df, scenario_df)
    
    return {
        'scenario_name': scenario_name,
        'scenario_results': scenario_df,
        'comparison': comparison
    }

