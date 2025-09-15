output = {
  "customer_info": {
    "name": "Eddie Widiono",
    "report_period": "August 2025",
    "days_in_period": 31,
    "comparison_period": "July 2025",
    "note": "July data contains extremely large values (likely meter/data error). Comparisons flagged as anomalous."
  },
  "executive_summary": {
    "current_total_energy_kwh": 3782.49,
    "current_total_cost_idr": 6426450.51,
    "previous_total_energy_kwh": 2206804.54,
    "previous_total_cost_idr": 3749360913.46,
    "change_total_energy_kwh": -2203022.05,
    "change_total_energy_percent": -99.83,
    "change_total_cost_percent": -21,
    "highlight_text": "Total consumption down ~99.8% vs July — likely July data anomaly rather than true reduction."
  },
  "energy_consumption_overview": {
    "peak_hour_kwh": 7.134048535694238,
    "peak_hour": 18,
    "low_hour_kwh": 3.9259011678551166,
    "low_hour": 6,
    "usage_trend_kwh": -71065.23,
    "usage_trend_percent": -99.83,
    "overview_text": "Average daily use ~122 kWh. Apparent ~99.8% drop vs July — anomaly suspected in July data; treat July comparisons with caution."
  },
  "source_breakdown": {
    "grid_import_kwh": 2972.3,
    "grid_export_kwh": 327.8,
    "solar_production_kwh": 1168.6,
    "solar_to_home_kwh": 810.19,
    "solar_to_grid_kwh": 327.8,
    "battery_charge_kwh": 113.83,
    "battery_discharge_kwh": 83.22,
    "self_consumed_solar_percent": 69.36,
    "self_sufficiency_percent": 21.42,
    "change_grid_import_kwh": -708320.26,
    "change_solar_production_kwh": -1496972.56,
    "solar_percentages": 21.42,
    "grid_percentages": 78.57,
    "battery_percentages": 2.2,
    "breakdown_text": "~69% of solar was self-consumed; grid still supplies majority (~78%) of consumption. July values appear erroneous and inflate comparisons."
  },
  "device_insights": {
    "devices": [
      {
        "device_name": "Dispenser Ruang Tamu",
        "energy_usage_kwh": 81.0,
        "previous_energy_usage_kwh": 21.15,
        "device_change_kwh": 59.85,
        "device_change_percent": 282.88,
        "device_percentage": 2.14
      },
      {
        "device_name": "Kulkas Ruang Tamu",
        "energy_usage_kwh": 74.65,
        "previous_energy_usage_kwh": 37681.95,
        "device_change_kwh": -37607.3,
        "device_change_percent": -99.8,
        "device_percentage": 1.97
      }
    ],
    "top_consume_percent": 2.14,
    "top_consume_kwh": 81.0,
    "top_consume_name": "Dispenser Ruang Tamu",
    "top_change_plus_percent": 282.88,
    "top_change_plus_comparison_kwh": 21.15,
    "top_change_plus_device": "Dispenser Ruang Tamu",
    "top_change_min_percent": -99.8,
    "top_change_min_comparison_kwh": 37681.95,
    "top_change_min_device": "Kulkas Ruang Tamu",
    "untracked_consumption_kwh": 3626.84,
    "previous_untracked_consumption_kwh": 2169101.44,
    "untracked_change_kwh": -2165474.6,
    "untracked_change_percent": -99.83,
    "noteworthy_devices": [
      "Kulkas Ruang Tamu (suspect July spike)",
      "Dispenser Ruang Tamu (usage up Aug)"
    ],
    "device_insight_text": "Fridge shows an extreme drop vs July (likely meter/device error). Dispenser consumption rose ~283% — verify usage pattern."
  },
  "cost_optimization": {
    "actual_cost_idr": 6426450.51,
    "previous_cost_idr": 3749360913.46,
    "cost_change_idr": -3742934462.95,
    "suggested_additional_savings_idr": 200000,
    "recommendations": [
      "Investigate July meter / export data for errors",
      "Shift discretionary loads to midday solar to raise self-consumption"
    ],
    "cost_insight_text": "Apparent ~3.74B IDR reduction vs July is driven by July data anomalies; current month cost ≈ 6.43M IDR."
  },
  "solar_battery_performance": {
    "solar_utilization_percent": 69.36,
    "battery_efficiency_percent": 73.13,
    "battery_cycles": 19.419378820081953,
    "solar_missed_self_consumption_kwh": 327.8,
    "performance_text": "Solar used well (~69% self-consumed). Battery round-trip (discharge/charge) observed ≈73% — lower than nominal 85%, monitor losses and routing."
  },
  "progress_trends": {
    "current_vs_last_period_kwh": -2203022.05,
    "current_vs_last_period_percent": -99.83,
    "solar_vs_last_period_kwh": -1496972.56,
    "solar_vs_last_period_percent": -99.92,
    "battery_vs_last_period_kwh": 5.13,
    "battery_vs_last_period_percent": 6.57,
    "trend_text": "Huge apparent drops in total and solar vs July (99.8–99.9%) — likely due to July data spikes. Battery performance roughly stable."
  },
  "environmental_impact": {
    "co2_avoided_kg": 838.71,
    "equivalent_km_driven_avoided": 4193.55,
    "equivalent_trees_planted": 39.94,
    "impact_text": "August solar production avoided ~839 kg CO2 — equivalent to ~4,194 km driven or ~40 trees' annual absorption."
  },
  "anomalies_and_opportunities": {
    "anomalies": [
      {
        "anomaly_type": "July data spike",
        "related_value": 1498141.16,
        "related_device_or_time": "July 2025 solar summary"
      },
      {
        "anomaly_type": "Device spike",
        "related_value": 37681.95,
        "related_device_or_time": "Kulkas Ruang Tamu (July)"
      }
    ],
    "opportunity": {
      "description": "Investigate July meter anomaly",
      "potential_savings_kwh": 2203022.05,
      "potential_savings_idr": 3742934462.95
    },
    "anomaly_summary_text": "July contains extreme outliers (solar and fridge). Recommend immediate data/meter verification before billing or trend conclusions."
  }
}