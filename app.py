import math
from playwright.sync_api import sync_playwright
import tempfile
from flask import Flask, request, render_template, send_file, make_response

app = Flask(__name__)
storage = {}

def format_rupiah(value):
    try:
        value = int(value)
    except (ValueError, TypeError):
        return value
    return f"{value:,.0f}".replace(",", ".")

def format_kwh(value):
    try:
        value = float(value)
    except (ValueError, TypeError):
        return value
    formatted = f"{value:,.1f}"
    formatted = formatted.replace(",", "X")  
    formatted = formatted.replace(".", ",")  
    formatted = formatted.replace("X", ".")  
    return formatted

def format_hour(hour):
    try:
        hour = int(hour)
    except (ValueError, TypeError):
        return hour

    if hour == 0:
        return "12 AM"
    elif 1 <= hour < 12:
        return f"{hour} AM"
    elif hour == 12:
        return "12 PM"
    elif 13 <= hour < 24:
        return f"{hour - 12} PM"
    else:
        return str(hour)  # if invalid hour
    
def hour_to_period(hour: int) -> str:
    try:
        hour = int(hour)
    except (ValueError, TypeError):
        return str(hour)

    if 0 <= hour <= 5:
        return "Early Morning Hours"
    elif 6 <= hour <= 11:
        return "Morning Hours"
    elif 12 <= hour <= 17:
        return "Afternoon Hours"
    elif 18 <= hour <= 21:
        return "Evening Hours"
    elif 22 <= hour <= 23:
        return "Late Night Hours"
    else:
        return "Invalid Hour"

def num_round(num):
    return round(num)

app.jinja_env.filters["round"] = num_round
app.jinja_env.filters["rupiah"] = format_rupiah
app.jinja_env.filters["kwh"] = format_kwh
app.jinja_env.filters["ampm"] = format_hour
app.jinja_env.filters["period"] = hour_to_period

@app.route("/report/residential/html", methods=["POST"])
def residential_html():
    data = request.get_json()
    return render_template("residential_energy_report.html", **data)


@app.route("/report/residential/pdf", methods=["POST"])
def residential_pdf():
    data = request.get_json()
    html_content = render_template("residential_energy_report.html", **data)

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
