# Automation QA Framework (Playwright + Pytest)

## Overview
UI automation framework built with Python, Playwright, and Pytest using Page Object Model.

## Tech Stack
- Python 3
- Playwright
- Pytest

## Project Structure
automation_qa/
├── pages/ # Page Object classes
├── tests/ # Test cases
├── screenshots/ # Screenshots on failure
├── videos/ # Videos on failure
├── conftest.py # Fixtures and hooks
└── README.md

## Features
- Page Object Model (POM)
- Pytest fixtures
- Smoke & regression tests
- Screenshots on test failure
- HTML test reports
- Video recording on failure

## Run Tests
```bash
pytest -v