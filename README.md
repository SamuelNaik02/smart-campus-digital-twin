# Smart Campus Digital Twin - Energy System

A comprehensive Digital Twin solution for simulating, predicting, and analyzing energy consumption in smart campus environments. This project demonstrates enterprise-level Python development with a focus on sustainability and energy efficiency.

---

## 📋 Table of Contents

- [What is a Digital Twin?](#what-is-a-digital-twin)
- [Project Overview](#project-overview)
- [Enterprise Relevance](#enterprise-relevance)
- [Sustainability Impact](#sustainability-impact)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)
- [Code Architecture](#code-architecture)
- [Future Enhancements](#future-enhancements)

---

## 🔷 What is a Digital Twin?

A **Digital Twin** is a virtual representation of a physical entity (in this case, buildings) that mirrors its real-world characteristics and behavior. It enables:

- **Simulation**: Test scenarios without affecting real systems
- **Prediction**: Forecast future behavior based on historical patterns
- **Optimization**: Identify opportunities for efficiency improvements
- **What-If Analysis**: Evaluate impact of changes before implementation

In this project, each building is represented as a Python class (`Building`) that simulates energy behavior based on occupancy, base load, and temperature conditions.

---

## 🎯 Project Overview

This project creates a Digital Twin system for a smart campus energy management system. It simulates energy consumption across multiple buildings, predicts future usage, and enables scenario analysis to support decision-making.

### Key Capabilities:

1. **Energy Simulation**: Calculate daily energy consumption for each building
2. **Predictive Analytics**: Forecast future energy needs using trend analysis
3. **Scenario Engine**: Run "what-if" analyses (e.g., 20% occupancy increase)
4. **Visualization**: Generate charts and graphs for data insights
5. **Data Analysis**: Use pandas for aggregation and reporting

---

## 🏢 Enterprise Relevance

This project demonstrates skills highly valued by enterprises like **NTT DATA**:

### Business Value:
- **Cost Optimization**: Identify energy waste and optimization opportunities
- **Sustainability**: Support ESG (Environmental, Social, Governance) goals
- **Risk Management**: Evaluate impact of changes before implementation
- **Strategic Planning**: Data-driven decision making for facility management

### Technical Skills Demonstrated:
- **Object-Oriented Design**: Clean class structure with Digital Twin pattern
- **Data Processing**: Pandas for data manipulation and aggregation
- **Simulation Logic**: Explainable, maintainable algorithms
- **Software Engineering**: Modular code, documentation, best practices
- **Visualization**: Clear, professional charts for stakeholders

### Industry Applications:
- **Facility Management**: Optimize building operations
- **Smart Cities**: Scale to city-wide energy management
- **Energy Sector**: Support grid load balancing
- **Consulting**: Provide analytics services to clients

---

## 🌱 Sustainability Impact

This Digital Twin directly supports sustainability initiatives:

### Environmental Benefits:
- **Energy Efficiency**: Identify buildings with high consumption
- **Carbon Footprint Reduction**: Optimize energy use to reduce emissions
- **Resource Optimization**: Better planning reduces waste
- **Compliance**: Track and report on sustainability metrics

### Use Cases:
- Campus-wide energy audits
- HVAC system optimization
- Occupancy-based energy management
- Climate change impact assessment
- Energy efficiency project ROI analysis

---

## 🛠 Tech Stack

- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Data visualization
- **NumPy**: Numerical computations (used by pandas)
- **Streamlit**: Web dashboard framework
- **Plotly**: Interactive visualizations

**Why This Stack?**
- Beginner-friendly yet powerful
- Industry-standard tools
- No complex ML libraries (keeps it simple and explainable)
- Easy to understand and maintain

---

## 📁 Project Structure

```
smart-campus-digital-twin/
│
├── data/
│   ├── buildings.csv           # Building metadata (ID, type, area, occupancy, base load)
│   └── energy_usage.csv        # Historical data (day, building_id, temperature)
│
├── src/
│   ├── __init__.py             # Package initialization
│   ├── digital_twin.py         # Building class (Digital Twin implementation)
│   ├── simulation.py           # Energy consumption simulation logic
│   ├── prediction.py           # Future consumption prediction
│   ├── scenarios.py            # What-if scenario engine
│   └── visualization.py        # Chart generation with matplotlib
│
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── dashboard.py                # Streamlit web dashboard (RECOMMENDED)
├── run.py                      # Command-line entry point
└── QUICK_START.md              # Quick start guide
```

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download

If you have the project files, navigate to the project directory:

```bash
cd smart-campus-digital-twin
```

### Step 2: Install Dependencies

Install required packages using pip:

```bash
pip install -r requirements.txt
```

This will install:
- pandas (>=2.0.0)
- matplotlib (>=3.7.0)
- numpy (>=1.24.0)

### Step 3: Verify Installation

Check that Python can import the required modules:

```bash
python -c "import pandas, matplotlib, numpy; print('All dependencies installed successfully!')"
```

---

## 💻 Usage

### Option 1: Web Dashboard (Recommended for Presentations) 🎨

Launch the interactive web dashboard:

```bash
python -m streamlit run dashboard.py
```

This will:
- Open a web browser automatically
- Display all results in an interactive dashboard
- Show interactive charts and visualizations
- Allow you to run what-if scenarios with sliders
- Present everything in a professional, easy-to-understand format

**Perfect for:**
- Job interviews and presentations
- Demonstrating the project to stakeholders
- Interactive exploration of results

### Option 2: Command Line Interface

Run the complete analysis from terminal:

```bash
python run.py
```

This will:
1. ✅ Run energy consumption simulation
2. ✅ Display aggregated results
3. ✅ Generate future predictions
4. ✅ Run a what-if scenario (20% occupancy increase)
5. ✅ Create visualization charts

### Expected Output

The script will print:
- Simulation results summary
- Daily energy consumption totals
- Average consumption by building type
- Predictions for the next 7 days
- Scenario comparison results
- Visualization files (if GUI available)

### Programmatic Usage

You can also use the modules individually:

```python
from src.simulation import simulate_energy_consumption
from src.prediction import predict_future_consumption
from src.scenarios import run_occupancy_increase_scenario

# Run simulation
results = simulate_energy_consumption()

# Generate predictions
predictions = predict_future_consumption(results, days_ahead=7)

# Run scenario
scenario = run_occupancy_increase_scenario(
    results, buildings_df, energy_df, increase_percentage=0.2
)
```

---

## ✨ Features

### 1. Digital Twin Implementation

Each building is represented as a `Building` class with:
- Attributes: ID, type, area, occupancy, base load
- Methods: Energy calculation based on real-world factors
- Updates: Simulate parameter changes (e.g., occupancy)

### 2. Energy Simulation

Simple, explainable formula:
```
Energy = base_load + (occupancy × occupancy_factor) + temperature_adjustment
```

Factors considered:
- **Base Load**: Baseline consumption when minimally occupied
- **Occupancy**: Each person adds energy (lights, devices, HVAC)
- **Temperature**: Heating/cooling needs based on external temperature

### 3. Prediction Module

Uses trend analysis:
- Calculates average consumption
- Identifies trends from recent vs. older data
- Applies trend factor to predict future consumption

### 4. What-If Scenario Engine

Test various scenarios:
- **Occupancy Changes**: "What if student population increases by 20%?"
- **Energy Efficiency**: "What if we upgrade HVAC systems (reduce base load by 10%)?"
- **Climate Change**: "What if average temperature increases by 5°C?"

### 5. Visualization

Generates professional charts:
- Energy consumption over time
- Comparison by building
- Building type analysis
- Scenario comparisons
- Future forecasts

### 6. Data Analysis

Uses pandas for:
- CSV reading and processing
- Grouping and aggregation
- Summary statistics
- Data manipulation

---

## 🏗 Code Architecture

### Design Principles

1. **Modularity**: Each module has a single, clear responsibility
2. **Readability**: Clean code with comments and docstrings
3. **Maintainability**: Easy to extend and modify
4. **Beginner-Friendly**: Simple algorithms, no complex ML
5. **Enterprise-Ready**: Professional structure and naming

### Module Responsibilities

- **`digital_twin.py`**: Core Building class implementation
- **`simulation.py`**: Orchestrates simulation using Digital Twins
- **`prediction.py`**: Implements prediction algorithms
- **`scenarios.py`**: Handles what-if scenario logic
- **`visualization.py`**: Creates charts and graphs
- **`run.py`**: Main entry point, orchestrates workflow

---

## 📊 Sample Results

After running `run.py`, you'll see:

```
Smart Campus Digital Twin - Energy System Simulation
======================================================================

Step 1: Running Energy Consumption Simulation...
✓ Simulation completed for 56 data points
  Date range: 2024-01-01 to 2024-01-07
  Buildings analyzed: 8

  Total Energy Consumption: 45,234.56 kWh
  Average Daily Consumption: 807.76 kWh

Step 2: Aggregating Results...
[Daily totals, building type averages, building totals...]

Step 3: Generating Future Predictions...
✓ Predictions generated for next 7 days
  Predicted Total (7 days): 5,654.32 kWh

Step 4: Running What-If Scenario (20% Occupancy Increase)...
  Original Total: 45,234.56 kWh
  Scenario Total: 47,456.78 kWh
  Difference: 2,222.22 kWh
  Percentage Change: 4.91%

Step 5: Generating Visualizations...
✓ All charts generated successfully
```

---

## 🔮 Future Enhancements

Potential improvements for production use:

1. **Real-Time Data Integration**: Connect to IoT sensors
2. **Machine Learning**: Add ML-based predictions
3. **Database Integration**: Store results in a database
4. **API Development**: REST API for external access
5. **Dashboard**: Web-based dashboard (e.g., Streamlit, Flask)
6. **Advanced Scenarios**: More complex what-if analyses
7. **Cost Analysis**: Integrate energy pricing data
8. **Alerts**: Notifications for anomalies

---

## 📝 Notes

### Beginner-Friendly Approach

This project intentionally avoids complex machine learning to:
- Keep the code understandable
- Make the math explainable
- Focus on software engineering principles
- Demonstrate core Python skills

### Enterprise-Level Quality

Despite simplicity, the code demonstrates:
- Professional structure
- Comprehensive documentation
- Modular design
- Clear naming conventions
- Error handling considerations

---

## 📄 License

This project is provided as-is for educational and demonstration purposes.

---

## 👤 Author

Created as a demonstration project for enterprise job applications, showcasing:
- Python programming skills
- Data science fundamentals
- Software engineering practices
- Domain knowledge (energy management, sustainability)

---

## 🤝 Contributing

This is a portfolio/demonstration project. For learning purposes, feel free to:
- Fork and modify
- Add new features
- Improve documentation
- Experiment with different scenarios

---

## 📚 References

- Digital Twin concept: Industry 4.0 standard for virtual representations
- Energy management: ISO 50001 standard for energy management systems
- Smart buildings: IoT and sensor integration for building automation

---

**Built with ❤️ for sustainable energy management**

