from abc import abstractmethod
from typing import Protocol

from server_app.application.data_transfer_objects.notification_dto import (
    NotificationDTO,
)


class SerializationMapper(Protocol):
    @abstractmethod
    def to_dict(self, dto: NotificationDTO) -> dict: ...

    @abstractmethod
    def from_dict(self, data: dict) -> NotificationDTO: ...
