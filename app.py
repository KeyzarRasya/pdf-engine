import math
from helper.filter import num_round, format_rupiah, format_kwh, format_hour, hour_to_period, ceil_value_with_unit
from helper.checker import check_missing_key, using_solar
from helper.progress import get_progress_summary
from playwright.sync_api import sync_playwright
import tempfile
import logging
from flask import Flask, request, render_template, send_file, make_response

app = Flask(__name__)
storage = {}

EXPECTED_TOKEN = "75519e83-0df9-4634-9d47-3bc6ef5534ad"

logger = logging.getLogger("gunicorn.error")


app.jinja_env.filters["round"] = num_round
app.jinja_env.filters["rupiah"] = format_rupiah
app.jinja_env.filters["kwh"] = format_kwh
app.jinja_env.filters["ampm"] = format_hour
app.jinja_env.filters["period"] = hour_to_period
app.jinja_env.filters["anomalies_unit"] = ceil_value_with_unit

@app.route("/report/residential/html", methods=["GET"])
def residential_html():
    # Provide minimal default data to prevent template rendering errors
    default_data = {
        "customer_info": {
            "report_period": "Sample Period",
            "customer_name": "Sample Customer"
        },
        "source_breakdown": {
            "grid_import_kwh": 0,
            "grid_export_kwh": 0,
            "solar_production_kwh": 0,
            "solar_to_home_kwh": 0,
            "solar_to_grid_kwh": 0,
            "battery_charge_kwh": 0,
            "battery_discharge_kwh": 0,
            "self_consumed_solar_percent": 0,
            "self_sufficiency_percent": 0,
            "change_grid_import_kwh": 0,
            "change_solar_production_kwh": 0,
            "solar_percentages": 0,
            "grid_percentages": 0,
            "battery_percentages": 0
        },
        "executive_summary": {
            "current_total_energy_kwh": 0,
            "current_total_cost_idr": 0,
            "previous_total_energy_kwh": 0,
            "previous_total_cost_idr": 0,
            "change_total_energy_kwh": 0,
            "change_total_energy_percent": 0,
            "change_total_cost_percent": 0,
            "highlight_text": "Sample Report",
            "hourly_energy_usage": [0] * 8
        },
        "energy_consumption_overview": {
            "peak_hour_kwh": 0,
            "peak_hour": 0,
            "low_hour_kwh": 0,
            "low_hour": 0,
            "usage_trend_kwh": 0,
            "usage_trend_percent": 0
        },
        "device_insights": {
            "top_consume_percent": 0,
            "top_consume_kwh": 0,
            "top_change_plus_percent": 0,
            "top_change_plus_comparison_kwh": 0,
            "top_change_min_percent": 0,
            "top_change_min_comparison_kwh": 0,
            "untracked_consumption_kwh": 0,
            "previous_untracked_consumption_kwh": 0,
            "untracked_change_kwh": 0,
            "untracked_change_percent": 0,
            "top_consume_name": "N/A",
            "top_change_plus_device": "N/A",
            "top_change_min_device": "N/A",
            "device_insight_text": "No insights",
            "devices": [{"device_name": "Sample", "energy_usage_kwh": 0, "device_percentage": 0}]
        },
        "cost_optimization": {
            "actual_cost_idr": 0,
            "previous_cost_idr": 0,
            "cost_change_idr": 0,
            "suggested_additional_savings_idr": 0,
            "recommendations": []
        },
        "solar_battery_performance": {
            "solar_utilization_percent": 0,
            "battery_efficiency_percent": 0,
            "battery_cycles": 0,
            "solar_missed_self_consumption_kwh": 0,
            "performance_text": "No performance data"
        },
        "progress_trends": {
            "current_vs_last_period_kwh": 0,
            "current_vs_last_period_percent": 0,
            "solar_vs_last_period_kwh": 0,
            "solar_vs_last_period_percent": 0,
            "battery_vs_last_period_kwh": 0,
            "battery_vs_last_period_percent": 0,
            "trend_text": "No trends"
        },
        "environmental_impact": {
            "co2_avoided_kg": 0,
            "equivalent_km_driven_avoided": 0,
            "equivalent_trees_planted": 0
        },
        "anomalies_and_opportunities": {
            "anomalies": [{"anomaly_type": "None", "related_device_or_time": "N/A"}],
            "opportunity": {"description": "N/A", "potential_savings_kwh": 0, "potential_savings_idr": 0},
            "anomaly_summary_text": "No anomalies"
        }
    }
    return render_template("old_code.html", **default_data, get_progress_summary=get_progress_summary)


@app.route("/report/residential/pdf", methods=["POST"])
def residential_pdf():

    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Token "):
        return {"error": "Missing or invalid Authorization header"}, 401

    token = auth_header.split("Token ")[1].strip()
    if token != EXPECTED_TOKEN:
        return {"error": "Unauthorized"}, 403

    data = request.get_json()
    check_missing_key(data)
    
    if using_solar(data):
        html_content = render_template("residential_energy_report.html", **data, get_progress_summary=get_progress_summary)
    else:
        html_content = render_template("report_no_solar.html", **data, get_progress_summary=get_progress_summary)
        
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp_pdf:
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page()
                page.set_content(html_content, wait_until="networkidle")
                page.pdf(path=tmp_pdf.name, 
                         format="A4",
                         print_background=True,
                         prefer_css_page_size=True,
                         margin={"top": "0cm", "right": "0cm", "bottom": "0cm", "left": "0cm"})
                browser.close()
        except Exception as e:
            logger.error(f"Playwright error: {str(e)}")
            return {"error": "Failed to generate PDF"}, 500
        return send_file(tmp_pdf.name, mimetype="application/pdf",
                         as_attachment=True, download_name="report.pdf")


@app.route("/health")
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=False)
