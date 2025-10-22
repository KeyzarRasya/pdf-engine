import logging

logger = logging.getLogger("gunicorn.error")

required_keys = [
    "source_breakdown", 
    "executive_summary", 
    "energy_consumption_overview",
    "device_insights",
    "cost_optimization",
    "solar_battery_performance",
    "progress_trends",
    "environmental_impact"
    ]

required_data = {
    "source_breakdown": [
        "grid_import_kwh",
        "grid_export_kwh",
        "solar_production_kwh",
        "solar_to_home_kwh",
        "solar_to_grid_kwh",
        "battery_charge_kwh",
        "battery_discharge_kwh",
        "self_consumed_solar_percent",
        "self_sufficiency_percent",
        "change_grid_import_kwh",
        "change_solar_production_kwh",
        "solar_percentages",
        "grid_percentages",
        "battery_percentages",
    ],

    "executive_summary": [
        "current_total_energy_kwh",
        "current_total_cost_idr",
        "previous_total_energy_kwh",
        "previous_total_cost_idr",
        "change_total_energy_kwh",
        "change_total_energy_percent",
        "change_total_cost_percent",
    ],

    "energy_consumption_overview": [
        "peak_hour_kwh",
        "peak_hour",
        "low_hour_kwh",
        "low_hour",
        "usage_trend_kwh",
        "usage_trend_percent",
    ],

    "device_insights": [
        "top_consume_percent",
        "top_consume_kwh",
        "top_change_plus_percent",
        "top_change_plus_comparison_kwh",
        "top_change_min_percent",
        "top_change_min_comparison_kwh",
        "untracked_consumption_kwh",
        "previous_untracked_consumption_kwh",
        "untracked_change_kwh",
        "untracked_change_percent",
    ],

    "cost_optimization": [
        "actual_cost_idr",
        "previous_cost_idr",
        "cost_change_idr",
        "suggested_additional_savings_idr",
    ],

    "solar_battery_performance": [
        "solar_utilization_percent",
        "battery_efficiency_percent",
        "battery_cycles",
        "solar_missed_self_consumption_kwh",
    ],

    "progress_trends": [
        "current_vs_last_period_kwh",
        "current_vs_last_period_percent",
        "solar_vs_last_period_kwh",
        "solar_vs_last_period_percent",
        "battery_vs_last_period_kwh",
        "battery_vs_last_period_percent",
    ],

    "environmental_impact": [
        "co2_avoided_kg",
        "equivalent_km_driven_avoided",
        "equivalent_trees_planted",
    ]
}

def check_missing_key(data):
    for key in required_keys:
        if key not in data or data[key] is None:
            logger.info(f"{key} is missing, creating empty dict")
            data[key] = {}

        for rd_key in required_data.get(key, []):
            if data[key].get(rd_key) is None:
                logger.info(f"{key}.{rd_key} is missing, setting to 0")
                data[key][rd_key] = 0

def using_solar(data):
    return data['source_breakdown']['solar_to_home_kwh'] > 0 or data['solar_battery_performance']['solar_utilization_percent'] > 0