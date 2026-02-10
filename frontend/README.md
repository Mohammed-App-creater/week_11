# Brent Oil Analysis - Interactive Dashboard

This is the frontend for the Bayesian Change Point Analysis project. It visualizes the results of the analysis, allowing stakeholders to explore price dynamics, structural breaks, and event impacts interactively.

## Key Features
- **Historical Price Chart**: Interactive area chart using Recharts.
- **Change Point Overlay**: Visualizes detected structural breaks on the timeline.
- **Event Explorer**: Filterable list of major geopolitical/economic events.
- **Metrics Panel**: High-level summary of regime statistics.
- **Narrative Insights**: Contextual explanation of the analysis.

## Setup & Running

1. **Install Dependencies**:
   ```bash
   npm install
   ```

2. **Run Development Server**:
   ```bash
   npm run dev
   ```
   The dashboard will be available at `http://localhost:5173`.

## Configuration
The frontend is configured to proxy API requests to `http://localhost:5000` (Flask backend) to avoid CORS issues during development. See `vite.config.js`.

## Tech Stack
- React 18
- Vite
- Tailwind CSS
- Recharts
- Axios
- Lucide React
