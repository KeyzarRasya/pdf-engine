FROM python:3.12.3-slim

WORKDIR /app

# Copy requirements.txt
COPY requirements.txt ./

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Install Playwright + Chromium
RUN pip install playwright \
    && playwright install --with-deps chromium

COPY . .

EXPOSE 8000

CMD ["gunicorn", "-w", "8", "-b", "0.0.0.0:8000", "--timeout", "120", "app:app"]