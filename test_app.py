"""
Simple tests for the oceanography Flask application
"""

import unittest
import json
from app import app
from models.oceanographic import OceanographicData, PWPModel
from utils.calculations import calculate_buoyancy_frequency, calculate_mld
import numpy as np


class TestFlaskApp(unittest.TestCase):
    """Test Flask application routes"""

    def setUp(self):
        """Set up test client"""
        self.app = app.test_client()
        self.app.testing = True

    def test_home_page(self):
        """Test home page loads"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'North Pacific Stratification', response.data)

    def test_regions_page(self):
        """Test regions page loads"""
        response = self.app.get('/regions')
        self.assertEqual(response.status_code, 200)

    def test_stratification_page(self):
        """Test stratification page loads"""
        response = self.app.get('/stratification')
        self.assertEqual(response.status_code, 200)

    def test_models_page(self):
        """Test models page loads"""
        response = self.app.get('/models')
        self.assertEqual(response.status_code, 200)

    def test_api_stratification_subarctic(self):
        """Test stratification API for subarctic"""
        response = self.app.get('/api/stratification/subarctic')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertIn('buoyancy_frequency', data)
        self.assertIn('potential_density', data)
        self.assertIn('salinity', data)
        self.assertIn('temperature', data)

    def test_api_stratification_subtropical(self):
        """Test stratification API for subtropical"""
        response = self.app.get('/api/stratification/subtropical')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertIn('buoyancy_frequency', data)

    def test_api_stratification_invalid(self):
        """Test stratification API with invalid region"""
        response = self.app.get('/api/stratification/invalid')
        self.assertEqual(response.status_code, 400)

    def test_api_model_woa(self):
        """Test model API for WOA observations"""
        response = self.app.get('/api/models/WOA')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertEqual(data['model'], 'WOA')
        self.assertIn('regions', data)

    def test_api_model_ncc(self):
        """Test model API for NCC model"""
        response = self.app.get('/api/models/NCC')
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertEqual(data['model'], 'NCC')


class TestOceanographicData(unittest.TestCase):
    """Test oceanographic data models"""

    def setUp(self):
        """Set up test data"""
        self.ocean_data = OceanographicData()

    def test_regions_defined(self):
        """Test that regions are properly defined"""
        self.assertIn('subarctic', self.ocean_data.REGIONS)
        self.assertIn('subtropical', self.ocean_data.REGIONS)

    def test_get_region_data(self):
        """Test getting region data"""
        data = self.ocean_data.get_region_data('subarctic')
        self.assertIsNotNone(data)
        self.assertIn('definition', data)
        self.assertIn('observations', data)

    def test_get_stratification_profile(self):
        """Test stratification profile calculation"""
        profile = self.ocean_data.get_stratification_profile('subarctic')
        self.assertIsNotNone(profile)
        self.assertIn('buoyancy_frequency', profile)
        self.assertGreater(len(profile['buoyancy_frequency']), 0)

    def test_get_model_data(self):
        """Test getting model data"""
        data = self.ocean_data.get_model_data('WOA')
        self.assertIsNotNone(data)
        self.assertIn('regions', data)

    def test_power_law_data(self):
        """Test power law relationship data"""
        data = self.ocean_data.get_power_law_data()
        self.assertIn('data', data)
        self.assertGreater(len(data['data']), 0)


class TestCalculations(unittest.TestCase):
    """Test oceanographic calculations"""

    def test_buoyancy_frequency(self):
        """Test buoyancy frequency calculation"""
        salinity = np.array([33.0, 33.2, 33.5, 33.8])
        temperature = np.array([12.0, 10.0, 8.0, 6.0])
        depths = np.array([10, 30, 50, 70])

        N, depth_mid = calculate_buoyancy_frequency(salinity, temperature, depths)

        self.assertEqual(len(N), len(depths) - 1)
        self.assertEqual(len(depth_mid), len(depths) - 1)
        self.assertTrue(np.all(N >= 0))  # N should be non-negative

    def test_mld_calculation(self):
        """Test MLD calculation"""
        salinity = np.array([33.0, 33.0, 33.5, 34.0, 34.2])
        temperature = np.array([12.0, 11.8, 10.0, 8.0, 7.0])
        depths = np.array([5, 15, 30, 60, 100])

        mld = calculate_mld(salinity, temperature, depths, threshold=0.125)

        self.assertGreater(mld, 0)
        self.assertLess(mld, depths[-1])


class TestPWPModel(unittest.TestCase):
    """Test PWP mixed layer model"""

    def setUp(self):
        """Set up test PWP model"""
        self.temperature = np.array([12.0, 11.5, 10.0, 8.0, 6.0])
        self.salinity = np.array([33.0, 33.1, 33.3, 33.6, 33.8])
        self.depths = np.array([6, 25, 50, 100, 150])

    def test_pwp_initialization(self):
        """Test PWP model initialization"""
        pwp = PWPModel(
            temperature=self.temperature,
            salinity=self.salinity,
            depths=self.depths,
            region='subarctic'
        )

        self.assertEqual(len(pwp.T), len(self.temperature))
        self.assertEqual(len(pwp.S), len(self.salinity))
        self.assertEqual(pwp.region, 'subarctic')

    def test_pwp_simulation(self):
        """Test PWP simulation run"""
        pwp = PWPModel(
            temperature=self.temperature,
            salinity=self.salinity,
            depths=self.depths,
            region='subarctic'
        )

        results = pwp.run_simulation()

        self.assertIn('final_mld', results)
        self.assertIn('mld_timeseries', results)
        self.assertIn('final_density', results)
        self.assertGreater(results['final_mld'], 0)


def run_tests():
    """Run all tests"""
    unittest.main()


if __name__ == '__main__':
    run_tests()
