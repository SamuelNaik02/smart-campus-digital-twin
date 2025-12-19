"""
Smart Campus Digital Twin Package

A comprehensive Digital Twin solution for simulating and analyzing
energy consumption in smart campus environments.
"""

from .digital_twin import Building
from .simulation import simulate_energy_consumption, aggregate_simulation_results
from .prediction import predict_future_consumption
from .scenarios import run_occupancy_increase_scenario
from .visualization import plot_energy_over_time, plot_building_energy, plot_building_type_comparison

__version__ = "1.0.0"

