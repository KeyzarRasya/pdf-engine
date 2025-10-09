import math
from helper.filter import num_round, format_rupiah, format_kwh, format_hour, hour_to_period
from helper.checker import check_missing_key
from helper.progress import get_progress_summary
from playwright.sync_api import sync_playwright
import tempfile
import logging
from flask import Flask, request, render_template, send_file, make_response

app = Flask(__name__)
storage = {}

logger = logging.getLogger("gunicorn.error")


app.jinja_env.filters["round"] = num_round
app.jinja_env.filters["rupiah"] = format_rupiah
app.jinja_env.filters["kwh"] = format_kwh
app.jinja_env.filters["ampm"] = format_hour
app.jinja_env.filters["period"] = hour_to_period

@app.route("/report/residential/html", methods=["GET"])
def residential_html():
    return render_template("old_code.html")


@app.route("/report/residential/pdf", methods=["POST"])
def residential_pdf():
    data = request.get_json()
    check_missing_key(data)
    
    html_content = render_template("residential_energy_report.html", **data, get_progress_summary=get_progress_summary)

    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp_pdf:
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
        return send_file(tmp_pdf.name, mimetype="application/pdf",
                         as_attachment=True, download_name="report.pdf")


if __name__ == "__main__":
    app.run(debug=False)
