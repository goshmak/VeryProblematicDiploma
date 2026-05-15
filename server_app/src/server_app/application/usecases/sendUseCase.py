from server_app.src.server_app.application.senders.emailSender import (
    EmailSender,
)
from server_app.src.server_app.application.ports.unitOfWork import UnitOfWork


class EmailSendUseCase:
    def __init__(self, es: EmailSender, uow: UnitOfWork) -> None:
        self._es = es
        self._uow = uow

    async def execute(self) -> None: ...
