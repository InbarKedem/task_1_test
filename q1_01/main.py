"""
TSP (Traveling Salesperson Problem) Flask Application
This application finds the shortest path through a set of locations starting and ending at (0,0).
"""

from flask import Flask, render_template, request, redirect, url_for
import itertools
import math
import re

app = Flask(__name__)


def parse_locations(locations_str):
    """
    Parse the locations string from the URL parameter.
    
    Args:
        locations_str: String in format "[(x1,y1),(x2,y2),...]"
    
    Returns:
        List of tuples representing locations, or None if invalid
    """
    try:
        # Remove any whitespace
        locations_str = locations_str.replace(" ", "")
        
        # Check if the format matches the expected pattern
        if not locations_str.startswith('[') or not locations_str.endswith(']'):
            return None
        
        # Use eval to parse the string (as suggested in the problem)
        locations = eval(locations_str)
        
        # Validate that it's a list
        if not isinstance(locations, list):
            return None
        
        # Check that list is not empty
        if len(locations) == 0:
            return None
        
        # Validate each location
        for loc in locations:
            # Must be a tuple
            if not isinstance(loc, tuple):
                return None
            # Must have exactly 2 dimensions
            if len(loc) != 2:
                return None
            # Both coordinates must be numbers
            if not (isinstance(loc[0], (int, float)) and isinstance(loc[1], (int, float))):
                return None
        
        return locations
    except:
        return None


def calculate_path_distance(path):
    """
    Calculate the total distance of a path.
    
    Args:
        path: List of tuples representing the order of locations
    
    Returns:
        Total distance of the path
    """
    total_distance = 0
    # Start at origin (0,0)
    current_point = (0, 0)
    
    for point in path:
        # Calculate Euclidean distance
        total_distance += math.dist(current_point, point)
        current_point = point
    
    # Return to origin
    total_distance += math.dist(current_point, (0, 0))
    
    return total_distance


def find_shortest_path(locations):
    """
    Find the shortest path through all locations starting and ending at (0,0).
    
    Args:
        locations: List of tuples representing locations
    
    Returns:
        Tuple of (shortest_distance, shortest_path)
    """
    # Generate all possible permutations
    all_permutations = itertools.permutations(locations)
    
    shortest_distance = float('inf')
    shortest_path = None
    
    # Find the permutation with the shortest distance
    for perm in all_permutations:
        distance = calculate_path_distance(perm)
        if distance < shortest_distance:
            shortest_distance = distance
            shortest_path = perm
    
    return shortest_distance, shortest_path


@app.route('/')
def home():
    """
    Home page route.
    Checks if locations parameter is provided in URL.
    If yes, redirects to results page.
    If no, shows the home page.
    """
    locations_str = request.args.get('locations')
    
    if locations_str:
        # Parse the locations
        locations = parse_locations(locations_str)
        
        if locations is None or len(locations) == 0:
            # Invalid input - show error
            return render_template('results.html', error=True)
        
        # Calculate shortest path
        shortest_distance, shortest_path = find_shortest_path(locations)
        
        # Build the path steps for display
        path_steps = []
        current_point = (0, 0)
        step_num = 1
        
        for point in shortest_path:
            path_steps.append({
                'step': step_num,
                'from': current_point,
                'to': point
            })
            current_point = point
            step_num += 1
        
        # Add return to origin
        path_steps.append({
            'step': step_num,
            'from': current_point,
            'to': (0, 0)
        })
        
        # Round distance to 3 decimal places
        shortest_distance = round(shortest_distance, 3)
        
        return render_template('results.html', 
                             distance=shortest_distance,
                             path_steps=path_steps,
                             error=False)
    
    return render_template('home_page.html')


@app.errorhandler(404)
def page_not_found(e):
    """
    Handle 404 errors by redirecting to home page.
    """
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run()
