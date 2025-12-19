"""
Digital Twin Module for Smart Campus Energy System

This module implements the Digital Twin concept, where each building
is represented as a Python class that simulates real-world energy behavior.

A Digital Twin is a virtual representation of a physical entity (in this case, a building)
that mirrors its real-world characteristics and behavior, enabling simulation,
prediction, and optimization.
"""


class Building:
    """
    Digital Twin representation of a building in the smart campus.
    
    This class simulates the energy behavior of a physical building based on:
    - Occupancy: Number of people in the building (affects energy usage)
    - Base load: Baseline energy consumption when building is minimally occupied
    - Temperature: External temperature (affects heating/cooling needs)
    - Area: Building size in square feet
    
    Attributes:
        building_id (str): Unique identifier for the building
        building_type (str): Type of building (e.g., Academic, Residential, Laboratory)
        area_sqft (float): Building area in square feet
        occupancy (int): Current number of occupants
        base_load (float): Baseline energy load in kWh/day
    """
    
    def __init__(self, building_id, building_type, area_sqft, occupancy, base_load):
        """
        Initialize a building Digital Twin.
        
        Args:
            building_id (str): Unique identifier for the building
            building_type (str): Type of building
            area_sqft (float): Building area in square feet
            occupancy (int): Number of occupants
            base_load (float): Baseline energy load in kWh/day
        """
        self.building_id = building_id
        self.building_type = building_type
        self.area_sqft = area_sqft
        self.occupancy = occupancy
        self.base_load = base_load
    
    def calculate_energy_consumption(self, temperature):
        """
        Calculate daily energy consumption based on current conditions.
        
        This method simulates real-world energy behavior using a simple,
        explainable formula that considers:
        1. Base load (always present)
        2. Occupancy factor (more people = more energy)
        3. Temperature factor (heating/cooling needs)
        
        Formula:
        Energy = base_load + (occupancy * occupancy_factor) + temperature_adjustment
        
        Args:
            temperature (float): External temperature in Celsius
            
        Returns:
            float: Total energy consumption in kWh/day
        """
        # Occupancy factor: each person contributes 2 kWh/day
        occupancy_factor = 2.0
        occupancy_energy = self.occupancy * occupancy_factor
        
        # Temperature adjustment: heating/cooling needs
        # Optimal temperature is 20°C
        # For every degree away from 20°C, add energy for heating/cooling
        optimal_temp = 20.0
        temp_difference = abs(temperature - optimal_temp)
        # Each degree difference adds 15 kWh/day per 1000 sqft
        temperature_energy = (temp_difference * 15.0 * self.area_sqft) / 1000.0
        
        # Total energy consumption
        total_energy = self.base_load + occupancy_energy + temperature_energy
        
        return round(total_energy, 2)
    
    def update_occupancy(self, new_occupancy):
        """
        Update the occupancy of the building (simulating real-time updates).
        
        Args:
            new_occupancy (int): New number of occupants
        """
        self.occupancy = new_occupancy
    
    def get_info(self):
        """
        Get a summary of the building's current state.
        
        Returns:
            dict: Dictionary containing building information
        """
        return {
            'building_id': self.building_id,
            'building_type': self.building_type,
            'area_sqft': self.area_sqft,
            'occupancy': self.occupancy,
            'base_load': self.base_load
        }
    
    def __repr__(self):
        """String representation of the building."""
        return (f"Building(building_id='{self.building_id}', "
                f"type='{self.building_type}', "
                f"occupancy={self.occupancy}, "
                f"base_load={self.base_load} kWh/day)")

