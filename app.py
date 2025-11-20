"""
Flask application for solving the Traveling Salesman Problem (TSP).
Starting and ending point is always (0, 0).
"""

from flask import Flask, request, render_template, redirect, url_for
import math
import ast

app = Flask(__name__)


def euclidean_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)


def solve_tsp(locations):
    """
    Solve TSP using nearest neighbor algorithm.
    Always starts and ends at (0, 0).
    
    Args:
        locations: List of (x, y) tuples representing locations to visit
        
    Returns:
        tuple: (path, total_distance)
        - path: List of points in order visited
        - total_distance: Total path length
    """
    if not locations:
        return [(0, 0), (0, 0)], 0.0
    
    # Start at origin
    path = [(0, 0)]
    unvisited = locations.copy()
    total_distance = 0.0
    current = (0, 0)
    
    # Visit all locations using nearest neighbor
    while unvisited:
        # Find nearest unvisited location
        nearest = min(unvisited, key=lambda loc: euclidean_distance(current, loc))
        distance = euclidean_distance(current, nearest)
        total_distance += distance
        path.append(nearest)
        unvisited.remove(nearest)
        current = nearest
    
    # Return to origin
    distance = euclidean_distance(current, (0, 0))
    total_distance += distance
    path.append((0, 0))
    
    return path, total_distance


def validate_locations(locations_str):
    """
    Validate and parse locations string.
    
    Args:
        locations_str: String representation of list of tuples
        
    Returns:
        list: Parsed locations if valid, None otherwise
    """
    try:
        # Parse the string as a Python literal
        locations = ast.literal_eval(locations_str)
        
        # Check if it's a list
        if not isinstance(locations, list):
            return None
        
        # Validate each location is a 2D numeric tuple
        for loc in locations:
            if not isinstance(loc, (list, tuple)):
                return None
            if len(loc) != 2:
                return None
            # Check if both elements are numeric
            if not (isinstance(loc[0], (int, float)) and isinstance(loc[1], (int, float))):
                return None
        
        # Convert all to tuples
        return [tuple(loc) for loc in locations]
    except (ValueError, SyntaxError):
        return None


@app.route('/')
def home():
    """Home page route."""
    locations_str = request.args.get('locations')
    
    if locations_str:
        # Validate and parse locations
        locations = validate_locations(locations_str)
        
        if locations is None:
            return render_template('error.html'), 400
        
        # Solve TSP
        path, total_distance = solve_tsp(locations)
        
        # Create step-by-step data for table
        steps = []
        for i in range(len(path) - 1):
            from_point = path[i]
            to_point = path[i + 1]
            distance = euclidean_distance(from_point, to_point)
            steps.append({
                'step': i + 1,
                'from': from_point,
                'to': to_point,
                'distance': distance
            })
        
        return render_template('results.html', 
                             total_distance=total_distance,
                             steps=steps)
    
    return render_template('home_page.html')


@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors by redirecting to home."""
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
