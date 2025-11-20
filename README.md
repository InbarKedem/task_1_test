# TSP Solver Flask Application

A web application that solves the Traveling Salesman Problem (TSP) using Flask.

## Description

This application calculates the optimal path for visiting a set of locations and returning to the origin point (0, 0) using the nearest neighbor algorithm with Euclidean distance.

## Features

- Solves TSP starting and ending at (0, 0)
- Accepts locations via URL parameter
- Validates input (2D numeric tuples)
- Displays total path length (3 decimal places)
- Shows step-by-step path in a table
- Handles invalid input with error messages
- Auto-redirects 404 errors to home page
- Supports N locations

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your browser and navigate to `http://localhost:5000/`

3. Use the URL parameter to provide locations:
```
http://localhost:5000/?locations=[(1,2),(3,4),(5,1)]
```

## Input Format

Locations must be provided as a list of 2D numeric tuples:
- Format: `[(x1,y1),(x2,y2),...]`
- Each location must have exactly 2 numeric values (x, y)
- Example: `[(1,2),(3,4),(5,1)]`

## Files

- `app.py`: Main Flask application with TSP solver
- `templates/home_page.html`: Home page with instructions and example
- `templates/results.html`: Results page displaying solution
- `templates/error.html`: Error page for invalid input
- `requirements.txt`: Python dependencies