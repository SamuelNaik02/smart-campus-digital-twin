"""
Visualization Module for Smart Campus Energy System

This module provides functions to visualize energy consumption data
using matplotlib, creating clean and informative charts.
"""

import matplotlib.pyplot as plt
import pandas as pd
from typing import Optional, List
from pathlib import Path


def plot_energy_over_time(simulation_df: pd.DataFrame, 
                          output_path: Optional[str] = None,
                          show_plot: bool = True):
    """
    Plot energy consumption over time for all buildings.
    
    Creates a line chart showing energy consumption trends across different days.
    
    Args:
        simulation_df (pd.DataFrame): Simulation results with columns:
                                     day, building_id, energy_consumption
        output_path (str, optional): Path to save the plot. If None, plot is shown only.
        show_plot (bool): Whether to display the plot
    """
    plt.figure(figsize=(12, 6))
    
    # Group by day and calculate total daily consumption
    daily_totals = simulation_df.groupby('day')['energy_consumption'].sum()
    
    plt.plot(daily_totals.index, daily_totals.values, marker='o', linewidth=2, markersize=6)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Total Energy Consumption (kWh)', fontsize=12)
    plt.title('Campus Energy Consumption Over Time', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    if show_plot:
        plt.show()
    else:
        plt.close()


def plot_building_energy(simulation_df: pd.DataFrame,
                        building_ids: Optional[List[str]] = None,
                        output_path: Optional[str] = None,
                        show_plot: bool = True):
    """
    Plot energy consumption for specific buildings.
    
    Args:
        simulation_df (pd.DataFrame): Simulation results
        building_ids (list, optional): List of building IDs to plot. If None, plots all.
        output_path (str, optional): Path to save the plot
        show_plot (bool): Whether to display the plot
    """
    plt.figure(figsize=(14, 7))
    
    df = simulation_df.copy()
    df = df.sort_values('day')
    
    if building_ids is None:
        building_ids = df['building_id'].unique()
    
    # Plot each building
    for building_id in building_ids:
        building_data = df[df['building_id'] == building_id]
        plt.plot(building_data['day'], building_data['energy_consumption'],
                marker='o', label=building_id, linewidth=2, markersize=5)
    
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Energy Consumption (kWh)', fontsize=12)
    plt.title('Energy Consumption by Building', fontsize=14, fontweight='bold')
    plt.legend(title='Building ID', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    if show_plot:
        plt.show()
    else:
        plt.close()


def plot_building_type_comparison(simulation_df: pd.DataFrame,
                                  output_path: Optional[str] = None,
                                  show_plot: bool = True):
    """
    Compare average energy consumption across different building types.
    
    Creates a bar chart showing average energy consumption by building type.
    
    Args:
        simulation_df (pd.DataFrame): Simulation results with building_type column
        output_path (str, optional): Path to save the plot
        show_plot (bool): Whether to display the plot
    """
    plt.figure(figsize=(10, 6))
    
    # Calculate average energy consumption by building type
    building_type_avg = simulation_df.groupby('building_type')['energy_consumption'].mean().sort_values(ascending=False)
    
    bars = plt.bar(building_type_avg.index, building_type_avg.values, 
                   color='steelblue', alpha=0.7, edgecolor='black', linewidth=1.2)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=10)
    
    plt.xlabel('Building Type', fontsize=12)
    plt.ylabel('Average Energy Consumption (kWh/day)', fontsize=12)
    plt.title('Average Energy Consumption by Building Type', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    if show_plot:
        plt.show()
    else:
        plt.close()


def plot_scenario_comparison(original_df: pd.DataFrame,
                            scenario_df: pd.DataFrame,
                            scenario_name: str,
                            output_path: Optional[str] = None,
                            show_plot: bool = True):
    """
    Compare original scenario with a what-if scenario.
    
    Creates a side-by-side comparison chart.
    
    Args:
        original_df (pd.DataFrame): Original simulation results
        scenario_df (pd.DataFrame): Scenario simulation results
        scenario_name (str): Name of the scenario
        output_path (str, optional): Path to save the plot
        show_plot (bool): Whether to display the plot
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Original scenario
    original_daily = original_df.groupby('day')['energy_consumption'].sum()
    ax1.plot(original_daily.index, original_daily.values, marker='o', 
             color='blue', linewidth=2, markersize=6)
    ax1.set_xlabel('Date', fontsize=11)
    ax1.set_ylabel('Total Energy Consumption (kWh)', fontsize=11)
    ax1.set_title('Original Scenario', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    # Scenario
    scenario_daily = scenario_df.groupby('day')['energy_consumption'].sum()
    ax2.plot(scenario_daily.index, scenario_daily.values, marker='o',
             color='red', linewidth=2, markersize=6)
    ax2.set_xlabel('Date', fontsize=11)
    ax2.set_ylabel('Total Energy Consumption (kWh)', fontsize=11)
    ax2.set_title(f'Scenario: {scenario_name}', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.tick_params(axis='x', rotation=45)
    
    # Set same y-axis scale for fair comparison
    y_min = min(original_daily.min(), scenario_daily.min())
    y_max = max(original_daily.max(), scenario_daily.max())
    ax1.set_ylim([y_min * 0.95, y_max * 1.05])
    ax2.set_ylim([y_min * 0.95, y_max * 1.05])
    
    plt.suptitle('Scenario Comparison', fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    if show_plot:
        plt.show()
    else:
        plt.close()


def plot_prediction_forecast(simulation_df: pd.DataFrame,
                            predictions_df: pd.DataFrame,
                            output_path: Optional[str] = None,
                            show_plot: bool = True):
    """
    Plot historical data with future predictions.
    
    Shows actual/simulated data in one color and predictions in another.
    
    Args:
        simulation_df (pd.DataFrame): Historical simulation data
        predictions_df (pd.DataFrame): Future predictions
        output_path (str, optional): Path to save the plot
        show_plot (bool): Whether to display the plot
    """
    plt.figure(figsize=(14, 7))
    
    # Historical data - daily totals
    historical_daily = simulation_df.groupby('day')['energy_consumption'].sum()
    plt.plot(historical_daily.index, historical_daily.values, 
            marker='o', color='blue', linewidth=2, markersize=6,
            label='Historical/Simulated')
    
    # Predictions - daily totals
    predictions_daily = predictions_df.groupby('day')['predicted_energy_consumption'].sum()
    plt.plot(predictions_daily.index, predictions_daily.values,
            marker='s', color='red', linewidth=2, markersize=6,
            linestyle='--', label='Predicted')
    
    # Add vertical line to separate historical and predicted
    last_historical_date = historical_daily.index.max()
    plt.axvline(x=last_historical_date, color='gray', linestyle=':', 
               linewidth=2, alpha=0.7, label='Forecast Start')
    
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Total Energy Consumption (kWh)', fontsize=12)
    plt.title('Energy Consumption Forecast', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    if show_plot:
        plt.show()
    else:
        plt.close()

