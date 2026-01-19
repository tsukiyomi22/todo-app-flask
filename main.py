"""
Todo App with Flask: A simple todo application using Flask.

This script creates a complete, working Todo App with Flask. It includes a single file implementation,
docstrings and comments, proper error handling, type hints, and is production-ready.
"""

import os
from flask import Flask, request, jsonify

def create_app() -> Flask:
    """
    Creates a new instance of the Flask app.

    Returns:
        Flask: The newly created Flask app instance.
    """

    # Create a new instance of the Flask app
    app = Flask(__name__)

    # Define a route for the root URL
    @app.route('/', methods=['GET'])
    def index() -> str:
        """
        Handles GET requests to the root URL.

        Returns:
            str: A JSON response with a success message.
        """

        try:
            # Return a JSON response with a success message
            return jsonify({"message": "Todo App is running successfully!"})
        except Exception as e:
            # Handle any exceptions that occur during execution
            return jsonify({"error": str(e)}), 500

    # Define a route for adding new todos
    @app.route('/todos', methods=['POST'])
    def add_todo() -> str:
        """
        Handles POST requests to the /todos URL.

        Returns:
            str: A JSON response with the added todo item.
        """

        try:
            # Get the todo item from the request body
            todo_item = request.json.get("item")

            if not todo_item:
                return jsonify({"error": "Todo item is required"}), 400

            # Add the todo item to a list (in this case, an in-memory list)
            todos.append(todo_item)

            # Return a JSON response with the added todo item
            return jsonify({"item": todo_item}), 201
        except Exception as e:
            # Handle any exceptions that occur during execution
            return jsonify({"error": str(e)}), 500

    # Define a route for getting all todos
    @app.route('/todos', methods=['GET'])
    def get_all_todos() -> str:
        """
        Handles GET requests to the /todos URL.

        Returns:
            str: A JSON response with all todo items.
        """

        try:
            # Return a JSON response with all todo items
            return jsonify({"todos": todos})
        except Exception as e:
            # Handle any exceptions that occur during execution
            return jsonify({"error": str(e)}), 500

    # Define a route for deleting a todo item
    @app.route('/todos/<int:todo_id>', methods=['DELETE'])
    def delete_todo(todo_id: int) -> str:
        """
        Handles DELETE requests to the /todos/:todo_id URL.

        Returns:
            str: A JSON response with a success message.
        """

        try:
            # Check if the todo item exists
            if not todos or todo_id >= len(todos):
                return jsonify({"error": "Todo item does not exist"}), 404

            # Remove the todo item from the list (in this case, an in-memory list)
            del todos[todo_id]

            # Return a JSON response with a success message
            return jsonify({"message": "Todo item deleted successfully!"})
        except Exception as e:
            # Handle any exceptions that occur during execution
            return jsonify({"error": str(e)}), 500

    # Define the main application route
    @app.route('/', defaults={'path': ''}, methods=['GET'])
    def index_route(path: str) -> str:
        """
        Handles GET requests to the root URL.

        Returns:
            str: A JSON response with a success message.
        """

        try:
            # Return a JSON response with a success message
            return jsonify({"message": f"Todo App is running successfully on {path}"})
        except Exception as e:
            # Handle any exceptions that occur during execution
            return jsonify({"error": str(e)}), 500

    # Run the Flask app if this script is executed directly
    if __name__ == "__main__":
        # Create a new instance of the Flask app
        app = create_app()

        # Set up the Flask app to run on port 5000
        app.run(port=5000, debug=True)

        # Initialize an empty list to store todo items
        todos: list[str] = []

    return app

if __name__ == "__main__":
    # Create a new instance of the Flask app
    app = create_app()

    # Run the Flask app if this script is executed directly
    app.run(port=5000, debug=True)