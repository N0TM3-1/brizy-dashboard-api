# Brizy Dashboard API

A simple Flask-based REST API for managing websites and clients, backed by a SQLite database. Includes endpoints for listing, searching, and retrieving websites and clients.

## Features

- List all websites and clients
- Search for websites and clients by name
- SQLite database for persistence
- Data generation script for populating the database

## Requirements

- Python 3.11+
- Flask

## Setup

1. **Clone the repository**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure environment variables:**
   Create a `.env` file in the project root:
   ```env
   FLASK_DEBUG=True
   FLASK_HOST=0.0.0.0
   DB_PATH=dashboard.db
   CLIENTS_COUNT=950
   WEBSITES_COUNT=950
   WEBSITE_NAME_LENGTH=10
   CLIENT_NAME_LENGTH=10
   WEBSITE_STATUS_MIN=1
   WEBSITE_STATUS_MAX=3
   ```
4. **Generate sample data:**
   ```bash
   python generate_data.py
   ```
5. **Run the API server:**
   ```bash
   python main.py
   ```

## API Endpoints

- `GET /hello` — Health check
- `GET /websites` — List all websites
- `GET /get-website/<website>` — Search websites by name
- `GET /clients` — List all clients
- `GET /get-client/<client>` — Search clients by name

## Project Structure

- `main.py` — Flask API server
- `db_op.py` — Database operations
- `generate_data.py` — Data generation script
- `dashboard.db` — SQLite database file
- `requirements.txt` — Python dependencies

## Environment Variables

All hardcoded values (database path, host, debug mode, data generation parameters) are now configurable via `.env`.

## License

This project is licenced under the [GNU General Public License 3.0](LICENSE)
