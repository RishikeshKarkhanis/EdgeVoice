import requests

MODULE_2_URL = "http://127.0.0.1:8000/interpret"
MODULE_3_URL = "http://127.0.0.1:8001/execute"


def send_to_module2(payload):

    response = requests.post(MODULE_2_URL, json=payload, timeout=180)

    response.raise_for_status()

    return response.json()


def send_to_module3(payload, dry_run=True):

    if payload.get("status") != "success":
        return None

    response = requests.post(
        MODULE_3_URL, params={"dry_run": dry_run}, json=payload, timeout=180
    )

    response.raise_for_status()

    return response.json()
