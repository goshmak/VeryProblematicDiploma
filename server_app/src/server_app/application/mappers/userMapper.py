from dataclasses import dataclass
from typing import final

from server_app.src.server_app.application.mapperProtocols.notifMapperProtocol import (
    DTOEntityMapper,
)
from server_app.application.data_transfer_objects.user_dto import UserDTO
from server_app.domain.entities.user import User
from server_app.application.mappers.enumMapper import EnumMapper


@final
@dataclass
class UserMapper(DTOEntityMapper):
    @staticmethod
    def to_entity(dto: UserDTO) -> User:
        return User(
            id=dto.id,
            createdAt=dto.createdAt,
            updatedAt=dto.updatedAt,
            email=dto.email,
            messengerID=dto.messengerID,
            is_email=dto.is_email,
            is_messenger=dto.is_messenger,
        )

    @staticmethod
    def to_dto(entity: User) -> UserDTO:
        return UserDTO(
            id=entity.id,
            createdAt=entity.createdAt,
            updatedAt=entity.updatedAt,
            email=entity.email,
            messengerID=entity.messengerID,
            is_email=entity.is_email,
            is_messenger=entity.is_messenger,
        )
