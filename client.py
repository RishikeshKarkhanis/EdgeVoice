import requests

from config import MODULE_2_URL, MODULE_3_URL, REQUEST_TIMEOUT


def post_request(url, payload, params=None):

    response = requests.post(url, json=payload, params=params, timeout=REQUEST_TIMEOUT)

    response.raise_for_status()

    result = response.json()

    if not isinstance(result, dict):
        raise ValueError("Invalid API response format.")

    return result


def send_to_module2(payload):

    return post_request(MODULE_2_URL, payload)


def send_to_module3(payload, dry_run=True):

    if payload.get("status") != "success":
        raise ValueError("Only successful Module 2 responses can be executed.")

    return post_request(MODULE_3_URL, payload, params={"dry_run": dry_run})
