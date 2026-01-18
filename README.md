# North Pacific Stratification Analysis Web Application

Interactive Flask application based on the research paper:

**Old, P., Hautala, S. L., & Thompson, L. (2019).** Differences in eastern North Pacific stratification and their potential impact on the depth of winter mixing in CMIP5 models. *Geophysical Research Letters, 46*, 12,136-12,145. https://doi.org/10.1029/2019GL084316

## Overview

This web application provides interactive visualization and analysis tools for exploring ocean stratification and mixed layer depth in the Eastern North Pacific. It examines biases in CMIP5 climate models and uses the Price-Weller-Pinkel (PWP) mixed layer model to quantify the impact of stratification differences on winter mixing depth.

## Features

### 1. Regional Analysis
- **Subarctic Gyre** (40-50°N, 140-160°W)
- **Subtropical Gyre** (20-30°N, 130-150°W)
- Regional characteristics and oceanographic processes
- Climate change impacts

### 2. Stratification Profiles
- Interactive visualization of temperature, salinity, and density profiles
- Buoyancy frequency (N) calculations
- Comparison between regions

### 3. CMIP5 Model Comparison
- 21 climate models from CMIP5 historical simulations (1950-2005)
- Model stratification biases
- Featured models: NCC (weak stratification), BNU (strong halocline), MOHC (compensating biases)

### 4. PWP Mixed Layer Model Simulator
- Run one-dimensional mixed layer simulations
- September to March evolution
- Common atmospheric forcing from OAFlux climatology
- Visualize MLD evolution and density profiles

### 5. Model-Observation Comparison
- Power law relationships: H ~ N^α
- PWP-MLD vs March MLD correlation
- Statistical summaries

## Installation

### Requirements
- Python 3.8+
- pip package manager

### Setup

1. **Clone or navigate to the project directory:**
```bash
cd /Users/patrickold/Documents/Projects/oceanography-app
```

2. **Create a virtual environment (recommended):**
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Running the Application

### Development Mode

```bash
python app.py
```

The application will start on http://localhost:5000

### Production Mode

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Project Structure

```
oceanography-app/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── models/
│   ├── __init__.py
│   └── oceanographic.py           # Ocean data models and PWP implementation
├── utils/
│   ├── __init__.py
│   └── calculations.py            # Oceanographic calculations
├── templates/                      # HTML templates
│   ├── base.html                  # Base template
│   ├── index.html                 # Home page
│   ├── regions.html               # Regional analysis
│   ├── stratification.html        # Stratification profiles
│   ├── models.html                # CMIP5 models
│   ├── pwp_simulator.html         # PWP simulator
│   ├── comparison.html            # Model comparison
│   ├── methodology.html           # Research methods
│   └── data_sources.html          # Data sources
└── static/
    ├── css/
    │   └── style.css              # Application styles
    ├── js/                        # JavaScript files (if needed)
    └── data/                      # Static data files (if needed)
```

## API Endpoints

### Regional Data
- `GET /api/stratification/<region>` - Get stratification profile for region (subarctic/subtropical)
- `GET /api/regional-stats/<region>` - Get statistical summary for region

### Model Data
- `GET /api/models/<model_name>` - Get data for specific CMIP5 model
- `GET /api/comparison/power-law` - Get power law relationship data

### PWP Simulation
- `POST /api/pwp/simulate` - Run PWP model simulation
  - Request body: `{temperature_profile, salinity_profile, depths, region}`
  - Returns: `{success, pwp_mld, mld_evolution, final_density_profile}`

## Key Concepts

### Stratification
Ocean stratification (measured by buoyancy frequency N) represents the resistance to vertical mixing:
- **N = √(-g/ρ × ∂ρ/∂z)**
- Higher N = stronger stratification = shallower mixing
- Controlled by temperature (thermocline) and salinity (halocline) gradients

### Mixed Layer Depth (MLD)
Depth of the surface mixed layer, defined as where density exceeds surface value by 0.125 kg/m³:
- Maximum in late winter (March in Northern Hemisphere)
- Controls air-sea gas exchange, nutrient supply, subduction
- Key link between surface and subsurface ocean

### PWP Model
One-dimensional mixed layer model simulating:
- Wind-driven shear mixing
- Convective adjustment
- Richardson number instability criteria

### Implications
MLD differences among models impact:
- CO₂ uptake and carbon storage
- Nutrient flux to euphotic zone
- Phytoplankton productivity
- Thermocline water properties via subduction
- Oxygen levels in subsurface waters

## Data Sources

1. **World Ocean Atlas 2013 v2 (WOA)** - Observational temperature/salinity (1955-2012)
2. **CMIP5** - 21 climate models, historical simulations (1950-2005)
3. **OAFlux** - Atmospheric forcing climatology (1985-2009)

## Technologies Used

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, JavaScript
- **Visualization:** Plotly.js
- **Scientific Computing:** NumPy, SciPy, Pandas
- **Oceanography:** seawater package (EOS-80)

## Citation

If you use this application or build upon this work, please cite the original paper:

```
Old, P., Hautala, S. L., & Thompson, L. (2019). Differences in eastern North
Pacific stratification and their potential impact on the depth of winter mixing
in CMIP5 models. Geophysical Research Letters, 46, 12,136-12,145.
https://doi.org/10.1029/2019GL084316
```

## Authors

**Original Research:**
- P. Old
- S. L. Hautala
- L. Thompson

School of Oceanography, University of Washington, Seattle, WA, USA

**Web Application:**
- Developed as an interactive implementation of the research findings

## License

This application is provided for educational and research purposes.

## Acknowledgments

- World Climate Research Program's Working Group on Coupled Modelling
- CMIP5 modeling groups for providing model output
- NOAA Climate Observations and Monitoring Program (OAFlux)
- Washington Sea Grant, NASA Space Grant Consortium
- National Science Foundation

## Future Enhancements

Potential additions:
- Upload custom temperature/salinity profiles
- Compare multiple models side-by-side
- Download results as CSV/JSON
- Additional CMIP6 models
- Time series analysis
- Advanced PWP model options (custom forcing)

## Troubleshooting

**Issue:** Module import errors
**Solution:** Ensure all dependencies are installed: `pip install -r requirements.txt`

**Issue:** Port already in use
**Solution:** Change port in app.py or kill process using port 5000

**Issue:** Plots not displaying
**Solution:** Check browser console for JavaScript errors, ensure Plotly.js is loading

## Contact

For questions about the original research, see the paper's contact information.

For issues with this web application, please open an issue in the repository.
