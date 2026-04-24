import json
import os
from datetime import datetime

from flask import Flask, jsonify, request
from flask_cors import CORS
from flasgger import Swagger

# Initialize Flask application.
app = Flask(__name__)

# Enable CORS to allow frontend (different port) to communicate with backend.
CORS(app)

# Initialize Swagger UI from YAML config file for API documentation.
swagger = Swagger(app, template_file="docs/swagger.yml")

# Define path to the JSON file used for storage.
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "tickets.json")


def read_tickets():
    """
    Read tickets from the JSON file.

    Returns:
        list: list of stored tickets.
    """

    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def write_tickets(tickets):
    """
    Write tickets to the JSON file.

    Args:
        tickets (list): list of tickets to store.
    """

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4, ensure_ascii=False)


@app.route("/", methods=["GET"])
def home():
    """
    Health check route.

    Returns:
        JSON response confirming API is running.
    """

    return jsonify({
        "message": "API Ibiza Party opérationnelle"
    })


@app.route("/tickets", methods=["POST"])
def create_ticket():
    """
    Create a new ticket reservation.

    Expected JSON payload:
        {
            "firstName": str,
            "lastName": str,
            "email": str,
            "ticketType": str
        }

    Returns:
        JSON response with success status and created ticket.
    """

    data = request.get_json()

    # Validate incoming data.
    if not data:
        return jsonify({
            "success": False,
            "message": "No data received."
        }), 400

    required_fields = ["firstName", "lastName", "email", "ticketType"]

    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({
                "success": False,
                "message": "All fields are required."
            }), 400

    # Read existing tickets.
    tickets = read_tickets()

    # Create new ticket object.
    new_ticket = {
        "id": len(tickets) + 1,
        "firstName": data["firstName"],
        "lastName": data["lastName"],
        "email": data["email"],
        "ticketType": data["ticketType"],
        "createdAt": datetime.now().isoformat()
    }

    # Save ticket.
    tickets.append(new_ticket)
    write_tickets(tickets)

    return jsonify({
        "success": True,
        "message": "Your reservation has been successfully recorded.",
        "ticket": new_ticket
    }), 201


@app.route("/tickets", methods=["GET"])
def get_tickets():
    """
    Retrieve all stored tickets.

    Returns:
        JSON response containing all tickets.
    """

    tickets = read_tickets()

    return jsonify({
        "success": True,
        "count": len(tickets),
        "tickets": tickets
    })


if __name__ == "__main__":
    # Run Flask development server.
    app.run(debug=True, port=5000)
