
# Tamper-evident Audit Log Library — EdTech

## Project Overview
This project is a Python-based audit logging library designed for online coaching institutes. It records changes made to student records and helps detect modifications to stored audit history.

## Features
- Field-level change detection.
- Detection of added, removed and updated fields.
- SHA-256 hash chain generation.
- Audit history verification.
- English, Hindi and Gujarati message support.
- Automated testing using pytest.

## Technologies Used
- Python 3.13
- Visual Studio Code
- SHA-256
- Pytest
- JSON

## Project Structure
- src/auditlog: Main library modules.
- tests: Automated test files.
- README.md: Project documentation.

## Installation
Install pytest:

    python -m pip install pytest

## Running the Tests
In PowerShell:

    $env:PYTHONPATH = "src"
    python -m pytest -v

## Security Note
The hash chain detects modifications to entries when the trusted chain head is protected. Production systems should securely store the latest trusted hash externally.

## Project Status
Core implementation and automated tests have been developed. Further integration and production-level security improvements may be required.
