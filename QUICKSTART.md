# Quick Start Guide

Get the North Pacific Stratification Analysis web application running in minutes!

## Quick Start (macOS/Linux)

```bash
# Navigate to project directory
cd /Users/patrickold/Documents/Projects/oceanography-app

# Run the application (automatic setup)
./run.sh
```

The application will automatically:
1. Create a virtual environment (if needed)
2. Install dependencies
3. Start the Flask server at http://localhost:5000

## Quick Start (Manual)

### 1. Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows

# Install packages
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

## Testing

Run the test suite to verify everything is working:

```bash
python test_app.py
```

Expected output: All tests should pass (18 tests OK)

## Application Features

Once the app is running, you can explore:

1. **Home Page** (`/`) - Overview and study summary
2. **Regions** (`/regions`) - Subarctic and subtropical analysis
3. **Stratification** (`/stratification`) - Interactive profile visualization
4. **CMIP5 Models** (`/models`) - Compare 21 climate models
5. **PWP Simulator** (`/pwp-simulator`) - Run mixed layer simulations
6. **Comparison** (`/comparison`) - Model-observation comparisons
7. **Methodology** (`/methodology`) - Research methods
8. **Data Sources** (`/data-sources`) - Data provenance

## Common Tasks

### View Stratification Profiles

1. Go to http://localhost:5000/stratification
2. Click "Subarctic" or "Subtropical" buttons
3. Examine salinity, temperature, buoyancy frequency, and density plots

### Compare Climate Models

1. Go to http://localhost:5000/models
2. Select a model from the dropdown (e.g., "NCC - Weak Stratification")
3. View regional profiles and statistics

### Run PWP Simulation

1. Go to http://localhost:5000/pwp-simulator
2. Select region (Subarctic or Subtropical)
3. Select initial profile (WOA, NCC, BNU, or MOHC)
4. Click "Run Simulation"
5. View MLD evolution and density profiles

### Explore Power Law Relationships

1. Go to http://localhost:5000/comparison
2. View scatter plots of N (stratification) vs H (mixed layer depth)
3. Compare theoretical curves (H ~ N^-2/3 and H ~ N^-3/4)

## API Usage Examples

The application provides REST API endpoints:

### Get Stratification Data

```bash
curl http://localhost:5000/api/stratification/subarctic
```

Returns JSON with:
- `depths` - depth levels (m)
- `buoyancy_frequency` - N values (s⁻¹)
- `potential_density` - ρ values (kg/m³)
- `salinity` - salinity (psu)
- `temperature` - temperature (°C)

### Get Model Data

```bash
curl http://localhost:5000/api/models/WOA
```

Returns model data for both regions

### Run PWP Simulation via API

```bash
curl -X POST http://localhost:5000/api/pwp/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "temperature_profile": [12.5, 12.0, 10.5, 8.5, 7.0],
    "salinity_profile": [32.8, 32.9, 33.0, 33.2, 33.5],
    "depths": [6, 12, 25, 50, 75],
    "region": "subarctic"
  }'
```

## Stopping the Application

Press `Ctrl+C` in the terminal where the Flask server is running.

## Troubleshooting

**Problem:** Port 5000 already in use

**Solution:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or change port in app.py (last line):
# app.run(debug=True, host='0.0.0.0', port=8080)
```

**Problem:** Module not found errors

**Solution:**
```bash
# Ensure you're in virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

**Problem:** Plots not showing

**Solution:**
- Check browser console for errors (F12)
- Ensure JavaScript is enabled
- Try a different browser (Chrome, Firefox recommended)

## Production Deployment

For production use with Gunicorn:

```bash
# Install gunicorn (already in requirements.txt)
pip install gunicorn

# Run with 4 worker processes
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Review [Methodology](http://localhost:5000/methodology) page in the app
- Explore [Data Sources](http://localhost:5000/data-sources) page
- Read the original paper: https://doi.org/10.1029/2019GL084316

## Getting Help

For questions about:
- **The research:** See the original paper's contact information
- **The application:** Check README.md or open an issue

Enjoy exploring North Pacific ocean stratification!
