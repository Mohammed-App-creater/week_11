# Brent Oil Analysis - Flask Backend API

This is the backend service for the Bayesian Change Point Analysis Dashboard. It provides RESTful APIs to access historical oil prices, detected structural breaks, and event data.

## key Features
- **Data Loading**: Efficiently loads and caches CSV data using Pandas.
- **API Endpoints**:
    - `GET /api/prices`: Historical price series (supports `start_date`, `end_date` filtering).
    - `GET /api/events`: Catalog of geopolitical and economic events.
    - `GET /api/change-points`: Results from the Bayesian analysis.
    - `GET /api/summary`: Aggregate statistics (volatility, average price, etc.).
- **CORS Support**: Enabled for seamless frontend integration.

## Setup & Running

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   python app.py
   ```
   The server will start at `http://localhost:5000`.

## Project Structure
- `app.py`: Application entry point.
- `routes/`: API route definitions (Blueprints).
- `utils/`: Helper functions (Data Loader).
