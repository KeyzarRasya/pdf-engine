# PDF Engine

This project generates PDF reports from HTML templates.

## Running the project

To run the project, you can use Docker Compose.

```bash
docker-compose up -d
```

This will build the Docker image and run the container in detached mode.

## Updating the project

If there are any changes to the code, you will need to rebuild the Docker image and restart the container.

```bash
docker-compose down
docker-compose up -d --build
```

This will stop and remove the existing container, rebuild the image with the latest changes, and start a new container.

## Testing

The project includes comprehensive tests for the residential PDF generation functionality. This section explains the test units in `test_residential_pdf.py`, detailing what each test case validates and how to run the tests.

### Overview

The test suite `TestResidentialPDFFunctionality` validates the residential PDF generation endpoint (`/report/residential/pdf`) in the Flask application. It ensures the endpoint can handle various data scenarios including valid data, missing fields, and error conditions.

### Test Cases

#### 1. `test_residential_pdf_endpoint_with_valid_data`

**Purpose**: Tests the PDF endpoint with complete, valid data containing all required fields for each section.

**Scenario**: 
- Provides a comprehensive JSON payload with all required fields populated
- Verifies that the endpoint returns a successful response (200 status)
- Confirms the response is a PDF file with correct content type
- Ensures the PDF is properly formatted as an attachment

**Expected Behavior**: The endpoint should generate a PDF successfully with all data properly rendered.

#### 2. `test_residential_pdf_endpoint_with_missing_required_fields`

**Purpose**: Tests the PDF endpoint when some required fields within sections are missing or incomplete.

**Scenario**:
- Provides JSON data with some required fields missing (but includes basic structure)
- The `checker.py` utility should fill missing values with defaults (0 for numbers, empty strings for text)
- Verifies that the endpoint still generates a PDF successfully (200 status)
- Confirms the response content type is PDF

**Expected Behavior**: The endpoint should handle missing fields gracefully using the `checker.py` to fill defaults and still generate a valid PDF.

#### 3. `test_residential_pdf_endpoint_without_required_sections`

**Purpose**: Tests the PDF endpoint when entire data sections are missing from the request.

**Scenario**:
- Provides minimal JSON data with only basic required sections (customer_info, executive_summary, etc.)
- Other sections are present but empty
- Verifies that the endpoint still generates a PDF successfully (200 status)
- Confirms the response content type is PDF

**Expected Behavior**: The endpoint should handle missing sections using the `checker.py` utility to create empty dictionaries and still generate a valid PDF.

#### 4. `test_residential_pdf_endpoint_with_invalid_json`

**Purpose**: Tests the PDF endpoint when the request contains invalid JSON data.

**Scenario**:
- Sends malformed JSON data as the request body
- Verifies that the endpoint returns an error response (400 status)
- Confirms the endpoint properly handles JSON parsing errors

**Expected Behavior**: The endpoint should return a 400 Bad Request error when receiving invalid JSON.

#### 5. `test_residential_pdf_endpoint_with_empty_request`

**Purpose**: Tests the PDF endpoint when the request body is empty.

**Scenario**:
- Sends an empty request body
- Verifies that the endpoint returns an error response (400 status)
- Confirms the endpoint properly handles empty request bodies

**Expected Behavior**: The endpoint should return a 400 Bad Request error when the request body is empty.

#### 6. `test_residential_pdf_endpoint_playwright_error`

**Purpose**: Tests the PDF endpoint when the Playwright browser automation library fails.

**Scenario**:
- Mocks the playwright library to throw an exception during PDF generation
- Sends valid JSON data to the endpoint
- Verifies that the endpoint returns an error response (500 status)
- Confirms the response is JSON with an error message

**Expected Behavior**: The endpoint should catch Playwright errors and return a 500 Internal Server Error with a JSON error message.

#### 7. `test_html_endpoint`

**Purpose**: Tests the HTML endpoint that renders the template without PDF generation.

**Scenario**:
- Makes a GET request to the `/report/residential/html` endpoint
- Verifies that the route exists and returns a response (200 or 500, depending on template variables)
- This endpoint is primarily for debugging template rendering

**Expected Behavior**: The route should exist and return a response, though it may return 500 if template variables are missing.

### How to Run the Tests

#### Prerequisites

Make sure you have the required dependencies installed:

```bash
pip install -r requirements.txt
```

#### Running All Tests

To run all tests, use pytest:

```bash
pytest test_residential_pdf.py
```

#### Running Specific Tests

To run a specific test:

```bash
pytest test_residential_pdf.py::TestResidentialPDFFunctionality::test_residential_pdf_endpoint_with_valid_data
```

#### Running Tests with Verbose Output

To see detailed output during test execution:

```bash
pytest -v test_residential_pdf.py
```

#### Running Tests with Coverage

To run tests and see code coverage:

```bash
pytest --cov=app test_residential_pdf.py
```

### Dependencies

The tests require:
- `pytest` for test execution
- `flask` for the test client
- `playwright` for PDF generation
- `unittest.mock` for mocking

These should be included in your `requirements.txt` file.

### Notes

- The tests use the Flask test client to simulate HTTP requests
- Mocking is used to test error conditions (like Playwright failures)
- The `checker.py` helper module ensures that missing data is filled with default values
- The application includes Jinja2 filters for formatting currency, kWh values, and time

## Note
Report_Agustus.json merupakan file json yang sudah diubah, format.py merupakan Report_Agustus.json yang menghighlight perubahan pada struktur JSON