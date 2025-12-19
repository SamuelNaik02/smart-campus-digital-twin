# Quick Start Guide - Smart Campus Digital Twin

## 🚀 Fastest Way to See the Project

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Launch Web Dashboard
```bash
python -m streamlit run dashboard.py
```

(If you get an error, try: `streamlit run dashboard.py`)

That's it! Your browser will open automatically showing:
- 📊 Interactive charts and visualizations
- 📈 Energy consumption analysis
- 🔮 Future predictions
- 🎯 What-if scenario engine
- 📋 All data in easy-to-read tables

---

## 📱 What You'll See

The dashboard has **5 main tabs**:

1. **📅 Over Time** - Daily energy consumption trends
2. **🏢 By Building** - Compare individual buildings
3. **🏛️ By Type** - Analysis by building type (Academic, Residential, etc.)
4. **🔮 Forecast** - Future energy consumption predictions
5. **📋 Data Tables** - Detailed data views

### Sidebar Features:
- **Run Simulation** button - Re-run the analysis
- **What-If Scenarios** - Test different scenarios:
  - Occupancy increase (0-50%)
  - Energy efficiency improvements
  - Climate change impacts

---

## 🎯 For Presentations

1. **Before the presentation:**
   ```bash
   streamlit run dashboard.py
   ```
   Let it load completely

2. **During presentation:**
   - Show the dashboard on your screen
   - Navigate through tabs to show different views
   - Use the sidebar to run scenarios live
   - Point out key metrics and insights

3. **Key talking points:**
   - "This dashboard shows real-time energy simulation"
   - "We can test what-if scenarios interactively"
   - "All data is visualized for easy understanding"
   - "The system predicts future consumption"

---

## 💻 Alternative: Command Line

If you prefer terminal output:

```bash
python run.py
```

This prints all results to the console and saves charts as PNG files.

---

## 🆘 Troubleshooting

**Dashboard won't open?**
- Make sure Streamlit is installed: `pip install streamlit`
- Check if port 8501 is available
- Try: `streamlit run dashboard.py --server.port 8502`

**Charts not showing?**
- Wait a few seconds for the simulation to complete
- Click "Run Complete Analysis" in the sidebar
- Check browser console for errors

**Need help?**
- Check the main README.md for detailed documentation
- Review the code comments in dashboard.py

---

**Enjoy exploring your Digital Twin system! 🎉**

