"""
Flask Application for North Pacific Stratification Analysis
Based on: Old et al. (2019) Geophysical Research Letters
"""

from flask import Flask, render_template, jsonify, request
import numpy as np
from models.oceanographic import OceanographicData, PWPModel
from utils.calculations import calculate_buoyancy_frequency, calculate_mld
import json
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# Initialize data
ocean_data = OceanographicData()


@app.route('/')
def index():
    """Main landing page with study overview"""
    return render_template('index.html')


@app.route('/regions')
def regions():
    """Display regional analysis for subarctic and subtropical regions"""
    subarctic = ocean_data.get_region_data('subarctic')
    subtropical = ocean_data.get_region_data('subtropical')

    return render_template('regions.html',
                         subarctic=subarctic,
                         subtropical=subtropical)


@app.route('/stratification')
def stratification():
    """Visualize stratification profiles and buoyancy frequency"""
    return render_template('stratification.html')


@app.route('/api/stratification/<region>')
def api_stratification(region):
    """API endpoint for stratification data

    Args:
        region: 'subarctic' or 'subtropical'
    """
    if region not in ['subarctic', 'subtropical']:
        return jsonify({'error': 'Invalid region'}), 400

    data = ocean_data.get_stratification_profile(region)
    return jsonify(data)


@app.route('/models')
def models():
    """Compare CMIP5 models"""
    model_list = ocean_data.get_available_models()
    return render_template('models.html', models=model_list)


@app.route('/api/models/<model_name>')
def api_model_data(model_name):
    """Get data for specific CMIP5 model

    Args:
        model_name: Model institutional tag (e.g., 'BCC', 'BNU', 'NCC')
    """
    model_data = ocean_data.get_model_data(model_name)
    if not model_data:
        return jsonify({'error': 'Model not found'}), 404

    return jsonify(model_data)


@app.route('/pwp-simulator')
def pwp_simulator():
    """PWP Mixed Layer Model simulator interface"""
    return render_template('pwp_simulator.html')


@app.route('/api/pwp/simulate', methods=['POST'])
def api_pwp_simulate():
    """Run PWP model simulation

    Expects JSON with:
        - temperature_profile: array of temperatures
        - salinity_profile: array of salinities
        - depths: array of depth values
        - region: 'subarctic' or 'subtropical'
    """
    data = request.json

    try:
        pwp = PWPModel(
            temperature=np.array(data['temperature_profile']),
            salinity=np.array(data['salinity_profile']),
            depths=np.array(data['depths']),
            region=data.get('region', 'subarctic')
        )

        # Run simulation from September to March
        results = pwp.run_simulation(start_month=9, end_month=3)

        return jsonify({
            'success': True,
            'pwp_mld': results['final_mld'],
            'mld_evolution': results['mld_timeseries'],
            'final_density_profile': results['final_density_profile']
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/comparison')
def comparison():
    """Model-observation comparison page"""
    return render_template('comparison.html')


@app.route('/api/comparison/power-law')
def api_power_law():
    """Get power law relationship data (H ~ N^α)"""
    data = ocean_data.get_power_law_data()
    return jsonify(data)


@app.route('/methodology')
def methodology():
    """Explain the methodology from the paper"""
    return render_template('methodology.html')


@app.route('/api/regional-stats/<region>')
def api_regional_stats(region):
    """Get statistical summary for a region

    Returns:
        - Mean stratification
        - MLD statistics
        - Model biases
    """
    if region not in ['subarctic', 'subtropical']:
        return jsonify({'error': 'Invalid region'}), 400

    stats = ocean_data.get_regional_statistics(region)
    return jsonify(stats)


@app.route('/data-sources')
def data_sources():
    """Information about data sources (WOA, OAFlux, CMIP5)"""
    sources = {
        'WOA': {
            'name': 'World Ocean Atlas 2013 v2',
            'period': '1955-2012',
            'resolution': '1°',
            'variables': ['temperature', 'salinity']
        },
        'OAFlux': {
            'name': 'Objectively Analyzed Air-sea Fluxes',
            'period': '1985-2009',
            'variables': ['heat flux', 'wind stress', 'evaporation']
        },
        'CMIP5': {
            'name': 'Coupled Model Intercomparison Project Phase 5',
            'period': '1950-2005',
            'models': 21,
            'experiment': 'historical'
        }
    }
    return render_template('data_sources.html', sources=sources)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
