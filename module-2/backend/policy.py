import re

from schemas import CommandResponse

SUPPORTED_APPS = {
    "chrome",
    "browser",
    "calculator",
    "settings",
    "spreadsheet",
    "word",
    "notepad",
}

SUPPORTED_KEYS = {
    "enter",
    "backspace",
    "escape",
    "space",
    "tab",
    "up",
    "down",
    "left",
    "right",
}

EXPECTED_PARAMETERS = {
    "app.open": {"application"},
    "app.close": {"application"},
    "app.switch": {"application"},
    "browser.search": {"query"},
    "keyboard.press": {"key", "count"},
    "keyboard.type": {"text"},
    "system.volume": {"direction", "amount"},
    "system.brightness": {"direction", "amount"},
    "system.screenshot": set(),
    "file.save": set(),
    "file.delete": {"name"},
    "spreadsheet.move": {"cell"},
    "spreadsheet.enter": {"cell", "value"},
    "browser.open": {"url"},
}


def deny(message: str) -> CommandResponse:
    return CommandResponse(status="denied", commands=[], message=message)


def clarify(message: str) -> CommandResponse:
    return CommandResponse(status="needs_clarification", commands=[], message=message)


def apply_policy(response: CommandResponse) -> CommandResponse:

    if response.status in ("denied", "needs_clarification"):
        return response

    requires_confirmation = False

    for command in response.commands:

        action = command.action
        params = command.parameters

        expected = EXPECTED_PARAMETERS.get(action)

        # Unsupported action
        if expected is None:
            return deny("Unsupported action.")

        # Missing parameters
        if expected - set(params):
            return clarify("Required command parameters are missing.")

        # Unexpected parameters
        if set(params) - expected:
            return deny("Unexpected command parameters.")

        # Empty parameters
        for value in params.values():
            if isinstance(value, str) and not value.strip():
                return clarify("Required information is missing.")

        # Application validation
        if action in ("app.open", "app.close", "app.switch"):
            application = params["application"]

            if not isinstance(application, str):
                return deny("Invalid application name.")

            application = application.lower().strip()

            if application not in SUPPORTED_APPS:
                return deny(f"Application '{application}' " "is not supported.")

            params["application"] = application

        # Keyboard validation
        elif action == "keyboard.press":

            key = params["key"]
            count = params["count"]

            if key not in SUPPORTED_KEYS:
                return deny("Unsupported keyboard key.")

            if type(count) is not int:
                return deny("Invalid keypress count.")

            if not 1 <= count <= 100:
                return deny("Keypress count must be between 1 and 100.")

        # Volume and brightness validation
        elif action in ("system.volume", "system.brightness"):

            direction = params["direction"]
            amount = params["amount"]

            if direction not in ("up", "down"):
                return deny("Invalid adjustment direction.")

            if type(amount) is not int:
                return deny("Invalid adjustment amount.")

            if not 1 <= amount <= 100:
                return deny("Adjustment must be between 1 and 100.")

        # Spreadsheet validation
        elif action in ("spreadsheet.move", "spreadsheet.enter"):

            cell = params["cell"]

            if not isinstance(cell, str):
                return deny("Invalid cell reference.")

            cell = cell.upper().strip()

            if not re.fullmatch(r"[A-Z]+[1-9][0-9]*", cell):
                return deny("Invalid spreadsheet cell.")

            params["cell"] = cell

        # File deletion requires confirmation
        elif action == "file.delete":

            if not isinstance(params["name"], str):
                return deny("Invalid filename.")

            requires_confirmation = True

        # Text validation
        elif action == "keyboard.type":

            if not isinstance(params["text"], str):
                return deny("Invalid text.")

        # Search validation
        elif action == "browser.search":

            if not isinstance(params["query"], str):
                return deny("Invalid search query.")

    if requires_confirmation:
        return CommandResponse(
            status="needs_confirmation",
            commands=response.commands,
            message="Please confirm the requested file deletion.",
        )

    if response.status == "needs_confirmation":
        return response

    return CommandResponse(status="success", commands=response.commands, message=None)
