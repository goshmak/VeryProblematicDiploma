from dataclasses import dataclass
from uuid import UUID
from datetime import datetime
from typing import final

from server_app.domain.errors import NotifEmptySubjectError, NotifEmptyBodyError
from server_app.domain.enums.notifType import NotifType
from server_app.domain.enums.notifStatus import NotifStatus
from server_app.domain.value_objects.notifContent import NotifContent


@final
@dataclass(frozen=True)
class Notification:
    id: UUID
    recipientID: UUID
    createdAt: datetime
    sentAt: datetime
    notifType: NotifType
    notifStatus: NotifStatus
    notifContent: NotifContent

    def __post_init__(self) -> None:
        self.check()

    def check(self):
        if not self.notifContent.subject:
            raise NotifEmptySubjectError("Отсутствует тема уведомления")
        if not self.notifContent.body:
            raise NotifEmptyBodyError("Отсутствует тело уведомления")
