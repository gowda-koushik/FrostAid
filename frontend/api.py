

import requests
from datetime import datetime


def fetch_emergency_requests(api_url):
    try:
        response = requests.get(
            f"{api_url}/requests",
            timeout=5
        )

        response.raise_for_status()

        api_data = response.json()

        emergency_requests = api_data.get(
            "emergency_requests", []
        )

        backend_connected = True
        last_updated = datetime.now().strftime(
            "%d %b %Y, %I:%M:%S %p"
        )
        connection_error = None

    except requests.exceptions.RequestException as error:
        emergency_requests = []
        backend_connected = False
        last_updated = "Unavailable"
        connection_error = str(error)

    return (
        emergency_requests,
        backend_connected,
        last_updated,
        connection_error
    )
