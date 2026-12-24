from typing import Literal
from pydantic import BaseModel, ConfigDict, model_validator

Action = Literal[
    "app.open",
    "app.close",
    "app.switch",
    "browser.search",
    "keyboard.press",
    "keyboard.type",
    "system.volume",
    "system.brightness",
    "system.screenshot",
    "file.save",
    "file.delete",
    "spreadsheet.move",
    "spreadsheet.enter",
    "browser.open",
]

Status = Literal["success", "needs_clarification", "needs_confirmation", "denied"]


class Command(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    action: Action
    parameters: dict[str, str | int | float]


class CommandResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    status: Status
    commands: list[Command]
    message: str | None

    @model_validator(mode="after")
    def validate_response(self):

        if self.status == "success":
            if not self.commands or self.message is not None:
                raise ValueError("Invalid success response")

        elif self.status == "needs_confirmation":
            if not self.commands or not self.message:
                raise ValueError("Invalid confirmation response")

        elif self.status in ("needs_clarification", "denied"):
            if self.commands or not self.message:
                raise ValueError("Invalid non-executable response")

        return self
