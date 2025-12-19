"""
Main Entry Point for Smart Campus Digital Twin System

This script runs the complete workflow:
1. Simulation of energy consumption
2. Prediction of future consumption
3. What-if scenario analysis
4. Visualization of results
"""

import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.simulation import (
    simulate_energy_consumption,
    aggregate_simulation_results,
    load_buildings_data,
    load_energy_data
)
from src.prediction import predict_future_consumption
from src.scenarios import run_occupancy_increase_scenario
from src.visualization import (
    plot_energy_over_time,
    plot_building_energy,
    plot_building_type_comparison,
    plot_scenario_comparison,
    plot_prediction_forecast
)

import pandas as pd


def main():
    """Main execution function."""
    
    print("=" * 70)
    print("Smart Campus Digital Twin - Energy System Simulation")
    print("=" * 70)
    print()
    
    # Step 1: Run Simulation
    print("Step 1: Running Energy Consumption Simulation...")
    print("-" * 70)
    simulation_results = simulate_energy_consumption()
    print(f"[OK] Simulation completed for {len(simulation_results)} data points")
    print(f"  Date range: {simulation_results['day'].min()} to {simulation_results['day'].max()}")
    print(f"  Buildings analyzed: {simulation_results['building_id'].nunique()}")
    print()
    
    # Display summary statistics
    total_energy = simulation_results['energy_consumption'].sum()
    avg_energy = simulation_results['energy_consumption'].mean()
    print(f"  Total Energy Consumption: {total_energy:,.2f} kWh")
    print(f"  Average Daily Consumption: {avg_energy:.2f} kWh")
    print()
    
    # Step 2: Aggregate Results
    print("Step 2: Aggregating Results...")
    print("-" * 70)
    aggregated = aggregate_simulation_results(simulation_results)
    
    print("\nDaily Total Energy Consumption:")
    print(aggregated['daily_totals'].to_string(index=False))
    print()
    
    print("\nAverage Energy Consumption by Building Type:")
    print(aggregated['building_type_avg'].to_string(index=False))
    print()
    
    print("\nTotal Energy Consumption by Building:")
    print(aggregated['building_totals'].to_string(index=False))
    print()
    
    # Step 3: Prediction
    print("Step 3: Generating Future Predictions...")
    print("-" * 70)
    predictions = predict_future_consumption(simulation_results, days_ahead=7)
    print(f"[OK] Predictions generated for next 7 days")
    
    predicted_total = predictions['predicted_energy_consumption'].sum()
    print(f"  Predicted Total (7 days): {predicted_total:,.2f} kWh")
    print(f"  Average Predicted Daily: {predicted_total/7:.2f} kWh/day")
    print()
    
    # Display sample predictions
    print("Sample Predictions (first 3 days):")
    sample_predictions = predictions.groupby('day')['predicted_energy_consumption'].sum().head(3)
    for date, energy in sample_predictions.items():
        print(f"  {date.strftime('%Y-%m-%d')}: {energy:,.2f} kWh")
    print()
    
    # Step 4: What-If Scenario
    print("Step 4: Running What-If Scenario (20% Occupancy Increase)...")
    print("-" * 70)
    buildings_df = load_buildings_data()
    energy_df = load_energy_data()
    
    scenario_result = run_occupancy_increase_scenario(
        simulation_results,
        buildings_df,
        energy_df,
        increase_percentage=0.2
    )
    
    comparison = scenario_result['comparison']
    print(f"Scenario: {scenario_result['scenario_name']}")
    print(f"  Original Total: {comparison['original_total_kwh']:,.2f} kWh")
    print(f"  Scenario Total: {comparison['scenario_total_kwh']:,.2f} kWh")
    print(f"  Difference: {comparison['total_difference_kwh']:,.2f} kWh")
    print(f"  Percentage Change: {comparison['percentage_change']:.2f}%")
    print()
    
    # Display per-building impact
    print("Per-Building Impact:")
    for building_id, row in comparison['building_comparison'].iterrows():
        print(f"  {building_id}: {row['difference']:+.2f} kWh ({row['percentage_change']:+.2f}%)")
    print()
    
    # Step 5: Visualization
    print("Step 5: Generating Visualizations...")
    print("-" * 70)
    
    try:
        # Plot 1: Energy over time
        print("  Generating: Energy Consumption Over Time")
        plot_energy_over_time(simulation_results, output_path="energy_over_time.png", show_plot=False)
        print("    [OK] Saved energy_over_time.png")
        
        # Plot 2: Building comparison
        print("  Generating: Energy Consumption by Building")
        plot_building_energy(simulation_results, output_path="building_energy.png", show_plot=False)
        print("    [OK] Saved building_energy.png")
        
        # Plot 3: Building type comparison
        print("  Generating: Building Type Comparison")
        plot_building_type_comparison(simulation_results, output_path="building_type_comparison.png", show_plot=False)
        print("    [OK] Saved building_type_comparison.png")
        
        # Plot 4: Scenario comparison
        print("  Generating: Scenario Comparison")
        plot_scenario_comparison(
            simulation_results,
            scenario_result['scenario_results'],
            scenario_result['scenario_name'],
            output_path="scenario_comparison.png",
            show_plot=False
        )
        print("    [OK] Saved scenario_comparison.png")
        
        # Plot 5: Prediction forecast
        print("  Generating: Energy Forecast")
        plot_prediction_forecast(simulation_results, predictions, output_path="energy_forecast.png", show_plot=False)
        print("    [OK] Saved energy_forecast.png")
        
    except Exception as e:
        print(f"  ⚠ Warning: Visualization error: {e}")
        print("    (This is normal if running in non-GUI environment)")
        print("    Visualizations can be generated separately if needed")
    
    print()
    print("=" * 70)
    print("Simulation Complete!")
    print("=" * 70)
    print("\nKey Insights:")
    print(f"  - Total campus energy consumption: {total_energy:,.2f} kWh over {simulation_results['day'].nunique()} days")
    print(f"  - Average daily consumption: {avg_energy:.2f} kWh")
    print(f"  - 20% occupancy increase would add {comparison['total_difference_kwh']:,.2f} kWh")
    print(f"  - Predicted consumption (next 7 days): {predicted_total:,.2f} kWh")
    print()
    print("All analysis complete. Check the generated plots for visual insights.")


if __name__ == "__main__":
    main()

