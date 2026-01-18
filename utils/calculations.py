"""
Oceanographic calculation utilities
"""

import numpy as np
import seawater as sw


def calculate_buoyancy_frequency(salinity, temperature, depths):
    """
    Calculate buoyancy frequency N = sqrt(-g/rho * drho/dz)

    Args:
        salinity: Salinity profile (psu)
        temperature: Temperature profile (°C)
        depths: Depth levels (m)

    Returns:
        tuple: (N values, depth midpoints)
    """
    g = 9.81  # m/s²

    # Calculate potential density
    rho = sw.dens(salinity, temperature, depths)

    # Vertical derivatives
    dz = np.diff(depths)
    drho = np.diff(rho)
    drho_dz = drho / dz

    # Buoyancy frequency at midpoints
    # For stable stratification: drho/dz > 0, so N = sqrt(g/rho * drho/dz)
    rho_mean = np.mean(rho)
    N = np.sqrt(np.maximum(g / rho_mean * drho_dz, 0))

    depth_mid = (depths[:-1] + depths[1:]) / 2

    return N, depth_mid


def calculate_mld(salinity, temperature, depths, threshold=0.125):
    """
    Calculate mixed layer depth using density threshold criterion

    Args:
        salinity: Salinity profile (psu)
        temperature: Temperature profile (°C)
        depths: Depth levels (m)
        threshold: Density difference threshold (kg/m³), default 0.125

    Returns:
        float: MLD in meters
    """
    # Calculate potential density
    rho = sw.dens(salinity, temperature, depths)

    # Reference density at shallowest point
    rho_ref = rho[0]

    # Find first depth where density exceeds threshold
    for i, (z, rho_val) in enumerate(zip(depths, rho)):
        if rho_val - rho_ref >= threshold:
            if i > 0:
                # Linear interpolation
                frac = (threshold - (rho[i - 1] - rho_ref)) / (rho[i] - rho[i - 1])
                mld = depths[i - 1] + frac * (depths[i] - depths[i - 1])
                return mld
            return z

    # If threshold not reached, return max depth
    return depths[-1]


def calculate_stratification_bias(model_N, obs_N):
    """
    Calculate stratification bias relative to observations

    Args:
        model_N: Model buoyancy frequency (s⁻¹)
        obs_N: Observed buoyancy frequency (s⁻¹)

    Returns:
        float: Bias (model - obs)
    """
    return np.mean(model_N) - np.mean(obs_N)


def power_law_fit(N_values, H_values, alpha=-2 / 3):
    """
    Fit power law relationship H = a * N^α

    Args:
        N_values: Buoyancy frequency values (s⁻¹)
        H_values: Mixed layer depths (m)
        alpha: Power law exponent (default -2/3)

    Returns:
        dict: Fitted parameters and predicted values
    """
    N_arr = np.array(N_values)
    H_arr = np.array(H_values)

    # Fit: log(H) = log(a) + α * log(N)
    log_N = np.log(N_arr)
    log_H = np.log(H_arr)

    # Given alpha, solve for a
    log_a = np.mean(log_H - alpha * log_N)
    a = np.exp(log_a)

    # Generate fitted curve
    N_fit = np.linspace(N_arr.min(), N_arr.max(), 100)
    H_fit = a * N_fit ** alpha

    return {
        'coefficient': a,
        'exponent': alpha,
        'N_fit': N_fit.tolist(),
        'H_fit': H_fit.tolist()
    }


def calculate_turner_angle(salinity, temperature, depths):
    """
    Calculate Turner angle to determine stratification type

    Args:
        salinity: Salinity profile (psu)
        temperature: Temperature profile (°C)
        depths: Depth levels (m)

    Returns:
        array: Turner angles in degrees
    """
    # Thermal expansion and haline contraction coefficients
    alpha = sw.alpha(salinity, temperature, depths)  # thermal expansion
    beta = sw.beta(salinity, temperature, depths)  # haline contraction

    # Vertical gradients
    dT = np.diff(temperature)
    dS = np.diff(salinity)
    dz = np.diff(depths)

    dT_dz = dT / dz
    dS_dz = dS / dz

    # Turner angle
    # Tu = arctan((alpha*dT/dz + beta*dS/dz) / (alpha*dT/dz - beta*dS/dz))
    alpha_mid = (alpha[:-1] + alpha[1:]) / 2
    beta_mid = (beta[:-1] + beta[1:]) / 2

    numerator = alpha_mid * dT_dz + beta_mid * dS_dz
    denominator = alpha_mid * dT_dz - beta_mid * dS_dz

    # Avoid division by zero
    denominator = np.where(np.abs(denominator) < 1e-10, 1e-10, denominator)

    Tu = np.arctan(numerator / denominator) * 180 / np.pi

    return Tu


def estimate_subduction_rate(mld_subtropical, mld_subarctic, distance_km=2000):
    """
    Estimate lateral induction term contribution to subduction

    Args:
        mld_subtropical: Subtropical MLD (m)
        mld_subarctic: Subarctic MLD (m)
        distance_km: Distance between regions (km)

    Returns:
        float: Approximate relative lateral induction contribution
    """
    # Simplified metric: (H_ST - H_SA) / (0.5 * (H_ST + H_SA))
    # From paper: represents u·∇H / H

    H_diff = mld_subtropical - mld_subarctic
    H_mean = 0.5 * (mld_subtropical + mld_subarctic)

    return H_diff / H_mean if H_mean > 0 else 0
