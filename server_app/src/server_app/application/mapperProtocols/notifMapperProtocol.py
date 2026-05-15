from abc import abstractmethod
from typing import Protocol

from server_app.domain.entities.notification import Notification
from server_app.application.data_transfer_objects.notification_dto import (
    NotificationDTO,
)


class DTOEntityMapper(Protocol):
    @abstractmethod
    def to_dto(self, entity: Notification) -> NotificationDTO: ...

    @abstractmethod
    def to_entity(self, dto: NotificationDTO) -> Notification: ...
