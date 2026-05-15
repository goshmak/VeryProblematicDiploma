from typing import Protocol


class MessengerSender(Protocol):
    botID: str
    chatID: str
    text: str
    method: str

    async def send(self, address: str) -> str: ...
