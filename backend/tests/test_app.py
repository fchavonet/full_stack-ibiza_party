import json
import os
import tempfile

import app as app_module


def setup_test_app():
    """
    Create a Flask test client with a temporary JSON storage file.

    Returns:
        tuple: Flask test client and temporary file path.
    """

    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b"[]")
    temp_file.close()

    app_module.DATA_FILE = temp_file.name
    app_module.app.config["TESTING"] = True

    return app_module.app.test_client(), temp_file.name


def test_home_route_returns_api_message():
    """
    Test that the home route returns a successful API status message.
    """

    client, temp_file = setup_test_app()

    response = client.get("/")
    data = response.get_json()

    os.remove(temp_file)

    assert response.status_code == 200
    assert data["message"] == "API Ibiza Party opérationnelle"


def test_create_ticket_success():
    """
    Test that a valid ticket reservation is created successfully.
    """

    client, temp_file = setup_test_app()

    payload = {
        "firstName": "Maxime",
        "lastName": "Dupont",
        "email": "maxime@example.com",
        "ticketType": "VIP",
    }

    response = client.post(
        "/tickets",
        data=json.dumps(payload),
        content_type="application/json",
    )

    data = response.get_json()

    os.remove(temp_file)

    assert response.status_code == 201
    assert data["success"] is True
    assert data["ticket"]["firstName"] == "Maxime"
    assert data["ticket"]["ticketType"] == "VIP"


def test_create_ticket_without_data_returns_error():
    """
    Test that an empty request returns a 400 error.
    """

    client, temp_file = setup_test_app()

    response = client.post(
        "/tickets",
        data=json.dumps({}),
        content_type="application/json",
    )

    data = response.get_json()

    os.remove(temp_file)

    assert response.status_code == 400
    assert data["success"] is False


def test_create_ticket_with_missing_field_returns_error():
    """
    Test that a request with a missing field returns a 400 error.
    """

    client, temp_file = setup_test_app()

    payload = {
        "firstName": "Maxime",
        "lastName": "Dupont",
        "email": "maxime@example.com",
    }

    response = client.post(
        "/tickets",
        data=json.dumps(payload),
        content_type="application/json",
    )

    data = response.get_json()

    os.remove(temp_file)

    assert response.status_code == 400
    assert data["success"] is False


def test_get_tickets_returns_created_ticket():
    """
    Test that stored tickets can be retrieved.
    """

    client, temp_file = setup_test_app()

    payload = {
        "firstName": "Maxime",
        "lastName": "Dupont",
        "email": "maxime@example.com",
        "ticketType": "VIP",
    }

    client.post(
        "/tickets",
        data=json.dumps(payload),
        content_type="application/json",
    )

    response = client.get("/tickets")
    data = response.get_json()

    os.remove(temp_file)

    assert response.status_code == 200
    assert data["success"] is True
    assert data["count"] == 1
    assert data["tickets"][0]["email"] == "maxime@example.com"
