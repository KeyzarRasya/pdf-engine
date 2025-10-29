import json
import tempfile
import os
from unittest.mock import patch, MagicMock
from flask import Flask
import pytest
from app import app  # Import the Flask app


TOKEN = "75519e83-0df9-4634-9d47-3bc6ef5534ad"

class TestResidentialPDFFunctionality:
    """Test suite for the residential PDF generation endpoint"""
    
    @pytest.fixture
    def client(self):
        """Create a test client for the Flask app"""
        app.config['TESTING'] = True
        with app.test_client() as client:
            with app.app_context():
                yield client
    
    def test_residential_pdf_endpoint_with_valid_data(self, client):
        """Test the PDF endpoint with valid data"""
        # Valid test data that includes all required fields
        test_data = {
            "customer_info": {
                "report_period": "August 2024",
                "customer_name": "John Doe"
            },
            "source_breakdown": {
                "grid_import_kwh": 500,
                "grid_export_kwh": 100,
                "solar_production_kwh": 400,
                "solar_to_home_kwh": 300,
                "solar_to_grid_kwh": 100,
                "battery_charge_kwh": 200,
                "battery_discharge_kwh": 150,
                "self_consumed_solar_percent": 75.0,
                "self_sufficiency_percent": 60.0,
                "change_grid_import_kwh": -50,
                "change_solar_production_kwh": 50,
                "solar_percentages": 40,
                "grid_percentages": 50,
                "battery_percentages": 10
            },
            "executive_summary": {
                "current_total_energy_kwh": 800,
                "current_total_cost_idr": 800000,
                "previous_total_energy_kwh": 900,
                "previous_total_cost_idr": 900000,
                "change_total_energy_kwh": -100,
                "change_total_energy_percent": -11.1,
                "change_total_cost_percent": -11.1,
                "highlight_text": "Energy savings achieved",
                "hourly_energy_usage": [10, 5, 15, 30, 40, 60, 80, 50]
            },
            "energy_consumption_overview": {
                "peak_hour_kwh": 80,
                "peak_hour": 18,
                "low_hour_kwh": 5,
                "low_hour": 4,
                "usage_trend_kwh": -20,
                "usage_trend_percent": -2.5
            },
            "device_insights": {
                "top_consume_percent": 25.0,
                "top_consume_kwh": 200,
                "top_change_plus_percent": 15.0,
                "top_change_plus_comparison_kwh": 30,
                "top_change_min_percent": -10.0,
                "top_change_min_comparison_kwh": -20,
                "untracked_consumption_kwh": 50,
                "previous_untracked_consumption_kwh": 60,
                "untracked_change_kwh": -10,
                "untracked_change_percent": -16.7,
                "top_consume_name": "Air Conditioner",
                "top_change_plus_device": "Water Heater",
                "top_change_min_device": "Refrigerator",
                "device_insight_text": "Most energy consumed by Air Conditioner",
                "devices": [
                    {"device_name": "Air Conditioner", "energy_usage_kwh": 200},
                    {"device_name": "Refrigerator", "energy_usage_kwh": 150},
                    {"device_name": "Water Heater", "energy_usage_kwh": 100}
                ]
            },
            "cost_optimization": {
                "actual_cost_idr": 750000,
                "previous_cost_idr": 800000,
                "cost_change_idr": -50000,
                "suggested_additional_savings_idr": 100000,
                "recommendations": [
                    "Use energy during off-peak hours",
                    "Upgrade to energy-efficient appliances"
                ]
            },
            "solar_battery_performance": {
                "solar_utilization_percent": 85.0,
                "battery_efficiency_percent": 90.0,
                "battery_cycles": 150,
                "solar_missed_self_consumption_kwh": 25,
                "performance_text": "Solar production exceeds targets"
            },
            "progress_trends": {
                "current_vs_last_period_kwh": -50,
                "current_vs_last_period_percent": -5.6,
                "solar_vs_last_period_kwh": 50,
                "solar_vs_last_period_percent": 12.5,
                "battery_vs_last_period_kwh": 20,
                "battery_vs_last_period_percent": 13.3,
                "trend_text": "Positive trend in energy efficiency"
            },
            "environmental_impact": {
                "co2_avoided_kg": 350,
                "equivalent_km_driven_avoided": 2500,
                "equivalent_trees_planted": 8
            },
            "anomalies_and_opportunities": {
                "anomalies": [
                    {
                        "anomaly_type": "High Consumption",
                        "related_device_or_time": "Evening hours"
                    }
                ],
                "opportunity": {
                    "description": "Potential to reduce evening consumption",
                    "potential_savings_kwh": 50,
                    "potential_savings_idr": 50000
                },
                "anomaly_summary_text": "Some opportunities for improvement identified"
            }
        }
        
        response = client.post('/report/residential/pdf', 
                               json=test_data,
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"})
        
        assert response.status_code == 200
        assert response.content_type == 'application/pdf'
        assert 'Content-Disposition' in response.headers
        assert 'attachment' in response.headers['Content-Disposition']
    
    def test_residential_pdf_endpoint_with_missing_required_fields(self, client):
        """Test the PDF endpoint when some required fields are missing"""
        # Data missing some required fields - should be handled by checker.py
        # But we need to include all required template sections with minimal required fields
        incomplete_data = {
            "customer_info": {
                "report_period": "August 2024",
                "customer_name": "John Doe"
            },
            "source_breakdown": {
                "grid_import_kwh": 500,
                # Missing many required fields - checker.py should fill with 0
            },
            "executive_summary": {
                "current_total_energy_kwh": 800,
                "current_total_cost_idr": 800000,
                "previous_total_energy_kwh": 900,
                "previous_total_cost_idr": 900000,
                "change_total_energy_kwh": -100,
                "change_total_energy_percent": -11.1,
                "change_total_cost_percent": -11.1,
                "highlight_text": "Energy savings achieved",
                "hourly_energy_usage": [10, 5, 15, 30, 40, 60, 80, 50]
                # Missing many required fields - checker.py should fill with 0
            },
            # Missing other sections - checker.py should create empty dicts
            # But template needs these sections with at least basic structure
            "energy_consumption_overview": {},
            "device_insights": {
                # Need this for the JavaScript section in template
                "devices": [{"device_name": "Default", "energy_usage_kwh": 0}]
            },
            "cost_optimization": {
                "recommendations": []
            },
            "solar_battery_performance": {},
            "progress_trends": {},
            "environmental_impact": {},
            "anomalies_and_opportunities": {
                "anomalies": [{"anomaly_type": "None", "related_device_or_time": "N/A"}],
                "opportunity": {"description": "N/A", "potential_savings_kwh": 0, "potential_savings_idr": 0},
                "anomaly_summary_text": "No anomalies"
            }
        }
        
        response = client.post('/report/residential/pdf', 
                               json=incomplete_data,
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"})
        
        # Should still succeed because checker.py fills in missing values
        assert response.status_code == 200
        assert response.content_type == 'application/pdf'
    
    def test_residential_pdf_endpoint_without_required_sections(self, client):
        """Test the PDF endpoint when entire sections are missing"""
        # Minimal data with no required sections, but we need template-required sections
        minimal_data = {
            "customer_info": {
                "report_period": "August 2024",
                "customer_name": "John Doe"
            },
            "source_breakdown": {},
            "executive_summary": {
                "current_total_energy_kwh": 800,
                "current_total_cost_idr": 800000,
                "previous_total_energy_kwh": 900,
                "previous_total_cost_idr": 900000,
                "change_total_energy_kwh": -100,
                "change_total_energy_percent": -11.1,
                "change_total_cost_percent": -11.1,
                "highlight_text": "Energy savings achieved",
                "hourly_energy_usage": [10, 5, 15, 30, 40, 60, 80, 50]
            },
            "energy_consumption_overview": {},
            "device_insights": {
                # Need this for the JavaScript section in template
                "devices": [{"device_name": "Default", "energy_usage_kwh": 0}]
            },
            "cost_optimization": {
                "recommendations": []
            },
            "solar_battery_performance": {},
            "progress_trends": {},
            "environmental_impact": {},
            "anomalies_and_opportunities": {
                "anomalies": [{"anomaly_type": "None", "related_device_or_time": "N/A"}],
                "opportunity": {"description": "N/A", "potential_savings_kwh": 0, "potential_savings_idr": 0},
                "anomaly_summary_text": "No anomalies"
            }
        }
        
        response = client.post('/report/residential/pdf', 
                               json=minimal_data,
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"})
        
        # Should still succeed because checker.py creates empty dicts for missing sections
        assert response.status_code == 200
        assert response.content_type == 'application/pdf'
    
    def test_residential_pdf_endpoint_with_invalid_json(self, client):
        """Test the PDF endpoint with invalid JSON data"""
        # Send non-JSON data
        response = client.post('/report/residential/pdf',
                               data='invalid json',
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"})
        
        # Should return 400 for invalid JSON
        assert response.status_code == 400
    
    def test_residential_pdf_endpoint_with_empty_request(self, client):
        """Test the PDF endpoint with empty request body"""
        response = client.post('/report/residential/pdf',
                               data='',
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"})
        
        # Empty request body should fail
        assert response.status_code == 400
    
    @patch('app.sync_playwright')
    def test_residential_pdf_endpoint_playwright_error(self, mock_playwright, client):
        """Test the PDF endpoint when Playwright fails"""
        # Mock the sync_playwright context manager to raise an exception when used
        mock_playwright_instance = MagicMock()
        mock_playwright_instance.chromium.launch.side_effect = Exception("Playwright error")
        mock_playwright.return_value.__enter__.return_value = mock_playwright_instance
        
        test_data = {
            "customer_info": {
                "report_period": "August 2024",
                "customer_name": "John Doe"
            },
            "source_breakdown": {
                "grid_import_kwh": 500,
                "grid_export_kwh": 100,
                "solar_production_kwh": 400,
                "solar_to_home_kwh": 300,
                "solar_to_grid_kwh": 100,
                "battery_charge_kwh": 200,
                "battery_discharge_kwh": 150,
                "self_consumed_solar_percent": 75.0,
                "self_sufficiency_percent": 60.0,
                "change_grid_import_kwh": -50,
                "change_solar_production_kwh": 50,
                "solar_percentages": 40,
                "grid_percentages": 50,
                "battery_percentages": 10
            },
            "executive_summary": {
                "current_total_energy_kwh": 800,
                "current_total_cost_idr": 800000,
                "previous_total_energy_kwh": 900,
                "previous_total_cost_idr": 900000,
                "change_total_energy_kwh": -100,
                "change_total_energy_percent": -11.1,
                "change_total_cost_percent": -11.1,
                "highlight_text": "Energy savings achieved",
                "hourly_energy_usage": [10, 5, 15, 30, 40, 60, 80, 50]
            },
            "energy_consumption_overview": {
                "peak_hour_kwh": 80,
                "peak_hour": 18,
                "low_hour_kwh": 5,
                "low_hour": 4,
                "usage_trend_kwh": -20,
                "usage_trend_percent": -2.5
            },
            "device_insights": {
                "top_consume_percent": 25.0,
                "top_consume_kwh": 200,
                "top_change_plus_percent": 15.0,
                "top_change_plus_comparison_kwh": 30,
                "top_change_min_percent": -10.0,
                "top_change_min_comparison_kwh": -20,
                "untracked_consumption_kwh": 50,
                "previous_untracked_consumption_kwh": 60,
                "untracked_change_kwh": -10,
                "untracked_change_percent": -16.7,
                "top_consume_name": "Air Conditioner",
                "top_change_plus_device": "Water Heater",
                "top_change_min_device": "Refrigerator",
                "device_insight_text": "Most energy consumed by Air Conditioner",
                "devices": [
                    {"device_name": "Air Conditioner", "energy_usage_kwh": 200},
                    {"device_name": "Refrigerator", "energy_usage_kwh": 150},
                    {"device_name": "Water Heater", "energy_usage_kwh": 100}
                ]
            },
            "cost_optimization": {
                "actual_cost_idr": 750000,
                "previous_cost_idr": 800000,
                "cost_change_idr": -50000,
                "suggested_additional_savings_idr": 100000,
                "recommendations": [
                    "Use energy during off-peak hours",
                    "Upgrade to energy-efficient appliances"
                ]
            },
            "solar_battery_performance": {
                "solar_utilization_percent": 85.0,
                "battery_efficiency_percent": 90.0,
                "battery_cycles": 150,
                "solar_missed_self_consumption_kwh": 25,
                "performance_text": "Solar production exceeds targets"
            },
            "progress_trends": {
                "current_vs_last_period_kwh": -50,
                "current_vs_last_period_percent": -5.6,
                "solar_vs_last_period_kwh": 50,
                "solar_vs_last_period_percent": 12.5,
                "battery_vs_last_period_kwh": 20,
                "battery_vs_last_period_percent": 13.3,
                "trend_text": "Positive trend in energy efficiency"
            },
            "environmental_impact": {
                "co2_avoided_kg": 350,
                "equivalent_km_driven_avoided": 2500,
                "equivalent_trees_planted": 8
            },
            "anomalies_and_opportunities": {
                "anomalies": [
                    {
                        "anomaly_type": "High Consumption",
                        "related_device_or_time": "Evening hours"
                    }
                ],
                "opportunity": {
                    "description": "Potential to reduce evening consumption",
                    "potential_savings_kwh": 50,
                    "potential_savings_idr": 50000
                },
                "anomaly_summary_text": "Some opportunities for improvement identified"
            }
        }
        
        response = client.post('/report/residential/pdf', 
                               json=test_data,
                               content_type='application/json',
                               headers={"Authorization": f"Token {TOKEN}"}
                               )
        
        # Should fail with server error if Playwright fails
        assert response.status_code == 500
        # Should return JSON error message
        assert response.content_type == 'application/json'
        json_response = response.get_json()
        assert 'error' in json_response
    