# TSP Application - Question 1

This is a Flask web application that solves the Traveling Salesperson Problem (TSP).

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Navigate to the q1_01 directory:
```bash
cd q1_01
```

2. Run the Flask application:
```bash
python main.py
```

3. Open your web browser and navigate to:
```
http://127.0.0.1:5000/
```

## Usage

### Home Page
The home page displays group information and an example link to test the TSP solver.

### TSP Query
To find the shortest path for a set of locations, use the following URL format:
```
http://127.0.0.1:5000/?locations=[(x1,y1),(x2,y2),(x3,y3)]
```

For example:
```
http://127.0.0.1:5000/?locations=[(1,1),(-1,-1),(2,3)]
```

### Input Format
- Locations must be in the format: `[(x1,y1),(x2,y2),...]`
- Each location must be a 2D coordinate (x,y)
- Coordinates must be numbers (integers or floats)
- No spaces between coordinates

### Features
- Calculates the shortest path starting and ending at (0,0)
- Displays the total distance (rounded to 3 decimal places)
- Shows the step-by-step path in a table format
- Input validation with error messages
- Automatic redirect to home page for non-existent routes
