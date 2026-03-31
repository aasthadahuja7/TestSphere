# Simple API Testing Project

This is a personal learning project built to demonstrate basic API testing and automation using Python. It tests the publicly available [Reqres.in](https://reqres.in) API using `pytest` and `requests`.

## Tech Stack
- **Python 3**
- **Requests** (for making HTTP calls)
- **Pytest** (for running assertions and organizing tests)

## Features Tested
- Fetching user data (GET)
- User Authentication / Login (POST)
- Error handling for invalid login attempts
- 404 Not Found handling for incorrect endpoints

## Project Setup

1. **Create and Activate a Virtual Environment:**
   Run these commands inside the project folder:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the tests:**
   ```bash
   pytest -v tests/
   ```

## Folder Structure
- `config.py`: Contains the base URL for the API so it's easy to change later.
- `requirements.txt`: Lists the Python libraries needed for the project.
- `tests/test_reqres_api.py`: Contains the actual test test scripts.
