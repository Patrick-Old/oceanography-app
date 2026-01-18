"""
Oceanographic Data Models and PWP Mixed Layer Model Implementation
Based on Old et al. (2019)
"""

import numpy as np
import seawater as sw
from datetime import datetime, timedelta


class OceanographicData:
    """Handles oceanographic data for North Pacific regions"""

    # Regional definitions from the paper
    REGIONS = {
        'subarctic': {
            'lat_range': (40, 50),
            'lon_range': (140, 160),  # West (negative values)
            'name': 'Eastern Subarctic Gyre'
        },
        'subtropical': {
            'lat_range': (20, 30),
            'lon_range': (130, 150),
            'name': 'Eastern Subtropical Gyre'
        }
    }

    # CMIP5 models from Table S1
    CMIP5_MODELS = [
        'BCC', 'BNU', 'CCCMA', 'CMCC', 'CNRM-CERFACS',
        'CSIRO-BOM', 'CSIRO-QCCCE', 'FIO', 'ICHEC', 'IPSL',
        'LASG-CESS', 'MIROC', 'MOHC', 'MPI-M', 'MRI',
        'NASA-GISS', 'NCAR', 'NCC', 'NIMR-KMA', 'NOAA-GFDL',
        'NSF-DOE-NCAR'
    ]

    def __init__(self):
        """Initialize with sample observational data"""
        self._initialize_sample_data()

    def _initialize_sample_data(self):
        """Create sample oceanographic profiles based on paper's Figure 2"""

        # Depth levels (meters)
        self.depths = np.array([6, 12, 25, 50, 75, 100, 125, 150, 175, 200, 250])

        # Subarctic August profiles (from WOA approximation)
        self.subarctic_obs = {
            'salinity': np.array([32.8, 32.9, 33.0, 33.2, 33.5, 33.7, 33.85, 33.95, 34.0, 34.05, 34.1]),
            'temperature': np.array([12.5, 12.0, 10.5, 8.5, 7.0, 6.0, 5.5, 5.2, 5.0, 4.8, 4.5]),
            'march_mld': 93  # meters
        }

        # Subtropical August profiles
        self.subtropical_obs = {
            'salinity': np.array([34.8, 34.85, 34.9, 35.0, 35.1, 35.15, 35.1, 35.0, 34.8, 34.6, 34.4]),
            'temperature': np.array([22.0, 21.5, 20.0, 17.5, 15.0, 13.0, 11.5, 10.5, 9.5, 8.5, 7.5]),
            'march_mld': 120  # meters
        }

        # Model examples with biases
        self.model_data = self._create_sample_models()

    def _create_sample_models(self):
        """Create sample model data with characteristic biases"""

        models = {}

        # NCC model - weak stratification, deep mixing
        models['NCC'] = {
            'subarctic': {
                'salinity': self.subarctic_obs['salinity'] + 0.3,  # Fresh bias reduced
                'temperature': self.subarctic_obs['temperature'] - 0.5,
                'pwp_mld': 250,
                'march_mld': 230
            },
            'subtropical': {
                'salinity': self.subtropical_obs['salinity'] - 0.2,
                'temperature': self.subtropical_obs['temperature'] - 1.0,
                'pwp_mld': 203,
                'march_mld': 195
            }
        }

        # BNU model - strong halocline, shallow mixing
        models['BNU'] = {
            'subarctic': {
                'salinity': self.subarctic_obs['salinity'] - 0.8,  # Strong fresh bias
                'temperature': self.subarctic_obs['temperature'] + 0.5,
                'pwp_mld': 55,
                'march_mld': 62
            },
            'subtropical': {
                'salinity': self.subtropical_obs['salinity'] - 0.3,
                'temperature': self.subtropical_obs['temperature'],
                'pwp_mld': 95,
                'march_mld': 88
            }
        }

        # MOHC model - compensating biases
        models['MOHC'] = {
            'subarctic': {
                'salinity': self.subarctic_obs['salinity'] - 0.5,
                'temperature': self.subarctic_obs['temperature'],
                'pwp_mld': 114,
                'march_mld': 105
            },
            'subtropical': {
                'salinity': self.subtropical_obs['salinity'] - 0.4,
                'temperature': self.subtropical_obs['temperature'] + 0.8,
                'pwp_mld': 125,
                'march_mld': 118
            }
        }

        # WOA observations
        models['WOA'] = {
            'subarctic': {
                'salinity': self.subarctic_obs['salinity'],
                'temperature': self.subarctic_obs['temperature'],
                'pwp_mld': 93,
                'march_mld': 107
            },
            'subtropical': {
                'salinity': self.subtropical_obs['salinity'],
                'temperature': self.subtropical_obs['temperature'],
                'pwp_mld': 120,
                'march_mld': 69
            }
        }

        return models

    def get_region_data(self, region):
        """Get regional definition and statistics"""
        if region not in self.REGIONS:
            return None

        return {
            'definition': self.REGIONS[region],
            'observations': getattr(self, f'{region}_obs'),
            'depths': self.depths.tolist()
        }

    def get_stratification_profile(self, region):
        """Calculate stratification profile (buoyancy frequency)"""
        if region not in self.REGIONS:
            return None

        obs = getattr(self, f'{region}_obs')

        # Calculate potential density
        rho = sw.dens(obs['salinity'], obs['temperature'], self.depths)

        # Calculate buoyancy frequency N = sqrt(-g/rho * drho/dz)
        g = 9.81
        dz = np.diff(self.depths)
        drho = np.diff(rho)
        drho_dz = drho / dz

        # N at midpoints
        # For stable stratification: drho/dz > 0, so N = sqrt(g/rho * drho/dz)
        N_squared = g / np.mean(rho) * drho_dz
        N = np.sqrt(np.maximum(N_squared, 0))  # Ensure non-negative
        depth_mid = (self.depths[:-1] + self.depths[1:]) / 2

        return {
            'depths': depth_mid.tolist(),
            'buoyancy_frequency': [float(x) if not np.isnan(x) else 0.0 for x in N],
            'potential_density': [float(x) for x in rho],
            'salinity': obs['salinity'].tolist(),
            'temperature': obs['temperature'].tolist()
        }

    def get_available_models(self):
        """Get list of available CMIP5 models"""
        return self.CMIP5_MODELS

    def get_model_data(self, model_name):
        """Get data for a specific model"""
        if model_name not in self.model_data:
            return None

        model = self.model_data[model_name]
        result = {'model': model_name, 'regions': {}}

        for region in ['subarctic', 'subtropical']:
            if region in model:
                rho = sw.dens(
                    model[region]['salinity'],
                    model[region]['temperature'],
                    self.depths
                )

                # Calculate N
                g = 9.81
                dz = np.diff(self.depths)
                drho = np.diff(rho)
                N_squared = g / np.mean(rho) * drho / dz
                N = np.sqrt(np.maximum(N_squared, 0))
                depth_mid = (self.depths[:-1] + self.depths[1:]) / 2

                result['regions'][region] = {
                    'salinity': model[region]['salinity'].tolist(),
                    'temperature': model[region]['temperature'].tolist(),
                    'potential_density': [float(x) for x in rho],
                    'buoyancy_frequency': [float(x) if not np.isnan(x) else 0.0 for x in N],
                    'buoyancy_depths': depth_mid.tolist(),
                    'pwp_mld': model[region]['pwp_mld'],
                    'march_mld': model[region]['march_mld']
                }

        return result

    def get_power_law_data(self):
        """Calculate power law relationships H ~ N^α"""
        data_points = []

        for model_name, model in self.model_data.items():
            for region in ['subarctic', 'subtropical']:
                if region in model:
                    # Calculate average N over PWP-MLD depth
                    sal = model[region]['salinity']
                    temp = model[region]['temperature']
                    mld = model[region]['pwp_mld']

                    # Get depths up to MLD
                    mask = self.depths <= mld
                    depths_mld = self.depths[mask]
                    sal_mld = sal[mask]
                    temp_mld = temp[mask]

                    if len(depths_mld) > 1:
                        rho = sw.dens(sal_mld, temp_mld, depths_mld)
                        dz = np.diff(depths_mld)
                        drho = np.diff(rho)
                        N_squared = 9.81 / np.mean(rho) * drho / dz
                        N_vals = np.sqrt(np.maximum(N_squared, 0))
                        N_avg = np.mean(N_vals)

                        if not np.isnan(N_avg) and N_avg > 0:
                            data_points.append({
                                'model': model_name,
                                'region': region,
                                'N': float(N_avg),
                                'H': mld
                            })

        return {'data': data_points}

    def get_regional_statistics(self, region):
        """Get statistical summary for region"""
        if region not in self.REGIONS:
            return None

        obs = getattr(self, f'{region}_obs')

        # Collect model MLDs
        model_mlds = []
        pwp_mlds = []

        for model_name, model in self.model_data.items():
            if model_name != 'WOA' and region in model:
                model_mlds.append(model[region]['march_mld'])
                pwp_mlds.append(model[region]['pwp_mld'])

        return {
            'region': region,
            'observed_march_mld': obs['march_mld'],
            'model_march_mld_mean': float(np.mean(model_mlds)) if model_mlds else None,
            'model_march_mld_std': float(np.std(model_mlds)) if model_mlds else None,
            'pwp_mld_mean': float(np.mean(pwp_mlds)) if pwp_mlds else None,
            'pwp_mld_std': float(np.std(pwp_mlds)) if pwp_mlds else None
        }


class PWPModel:
    """
    Price-Weller-Pinkel Mixed Layer Model
    Simplified implementation based on Price et al. (1986)
    """

    def __init__(self, temperature, salinity, depths, region='subarctic'):
        """
        Initialize PWP model

        Args:
            temperature: Temperature profile (°C)
            salinity: Salinity profile (psu)
            depths: Depth levels (m)
            region: 'subarctic' or 'subtropical'
        """
        self.T = np.array(temperature, dtype=float)
        self.S = np.array(salinity, dtype=float)
        self.z = np.array(depths, dtype=float)
        self.region = region

        # Constants from the paper
        self.heat_flux_correction = 41.13 if region == 'subarctic' else 26.47  # W/m²

        # Physical constants
        self.cp = 3985  # J/(kg·K) specific heat
        self.rho0 = 1025  # kg/m³ reference density

    def run_simulation(self, start_month=9, end_month=3):
        """
        Run PWP simulation from September (month 9) to March (month 3)

        Returns:
            dict with final MLD, timeseries, and final density profile
        """
        # Simplified simulation
        # In reality, this would integrate atmospheric forcing daily

        # Calculate initial density
        rho_initial = sw.dens(self.S, self.T, self.z)

        # Estimate final MLD using simplified approach
        # This is a placeholder - full PWP requires time-stepping
        mld = self._estimate_winter_mld()

        # Create timeseries (placeholder)
        days = np.arange(0, 210, 7)  # Weekly from Sep to Mar
        mld_series = mld * (1 - np.exp(-days / 60))  # Exponential deepening

        # Final density profile
        rho_final = rho_initial.copy()

        return {
            'final_mld': float(mld),
            'mld_timeseries': {
                'days': days.tolist(),
                'mld': mld_series.tolist()
            },
            'final_density_profile': [float(x) for x in rho_final]
        }

    def _estimate_winter_mld(self):
        """
        Estimate winter MLD based on stratification
        Simplified version of full PWP integration
        """
        # Calculate buoyancy frequency
        rho = sw.dens(self.S, self.T, self.z)
        g = 9.81

        # Find depth where density difference exceeds threshold
        delta_rho_threshold = 0.125  # kg/m³ (from paper)
        rho_surface = rho[0]

        for i, (z, rho_val) in enumerate(zip(self.z, rho)):
            if rho_val - rho_surface >= delta_rho_threshold:
                # Interpolate
                if i > 0:
                    frac = (delta_rho_threshold - (rho[i - 1] - rho_surface)) / (
                            rho[i] - rho[i - 1])
                    mld = self.z[i - 1] + frac * (self.z[i] - self.z[i - 1])
                    return mld
                return self.z[i]

        # If threshold not reached, return maximum depth
        return self.z[-1]
