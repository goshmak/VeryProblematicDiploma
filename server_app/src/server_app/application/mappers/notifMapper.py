from dataclasses import dataclass
from typing import final

from server_app.application.data_transfer_objects.notification_dto import (
    NotificationDTO,
)
from server_app.src.server_app.application.mapperProtocols.notifMapperProtocol import (
    DTOEntityMapper,
)
from server_app.domain.entities.notification import Notification
from server_app.application.mappers.enumMapper import EnumMapper


@final
@dataclass
class NotificationMapper(DTOEntityMapper):
    @staticmethod
    def to_entity(dto: NotificationDTO) -> Notification:
        return Notification(
            id=dto.id,
            recipientID=dto.recipientID,
            createdAt=dto.createdAt,
            sentAt=dto.sentAt,
            notifType=EnumMapper.map_notifType(dto.notifType),
            notifStatus=EnumMapper.map_notifStatus(dto.notifStatus),
            notifContent=dto.notifContent,
        )

    @staticmethod
    def to_dto(entity: Notification) -> NotificationDTO:
        return NotificationDTO(
            id=entity.id,
            recipientID=entity.recipientID,
            createdAt=entity.createdAt,
            sentAt=entity.sentAt,
            notifType=entity.notifType,
            notifStatus=entity.notifStatus,
            notifContent=entity.notifContent,
        )
