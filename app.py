import math
from helper.filter import num_round, format_rupiah, format_kwh, format_hour, hour_to_period, ceil_value_with_unit
from helper.checker import check_missing_key, using_solar
from helper.progress import get_progress_summary
from playwright.sync_api import sync_playwright
import tempfile
import logging
from flask import Flask, request, render_template, send_file, make_response
import threading
import atexit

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

playwright = sync_playwright().start()
browser = playwright.chromium.launch()
lock = threading.Lock()

@app.route("/report/residential/pdf", methods=["POST"])
def residential_pdf():
    logger.info("IN")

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
            with lock:
                page = browser.new_page()
                page.set_content(html_content, wait_until="networkidle")
                page.pdf(path=tmp_pdf.name, 
                        format="A4",
                        print_background=True,
                        prefer_css_page_size=True,
                        margin={"top": "0cm", "right": "0cm", "bottom": "0cm", "left": "0cm"})
                page.close()
        except Exception as e:
            logger.error(f"Playwright error: {str(e)}")
            return {"error": "Failed to generate PDF"}, 500
        return send_file(tmp_pdf.name, mimetype="application/pdf",
                         as_attachment=True, download_name="report.pdf")

def close_playwright():
    print("Closing Playwright browser and context...")
    try:
        browser.close()
        playwright.stop()
    except Exception as e:
        print(f"Error closing browser: {e}")

atexit.register(close_playwright)

@app.route("/health")
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=False)
