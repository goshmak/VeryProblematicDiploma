from abc import abstractmethod
from typing import Protocol

from server_app.domain.entities.user import User
from server_app.application.data_transfer_objects.user_dto import UserDTO


class DTOEntityMapper(Protocol):
    @abstractmethod
    def to_dto(self, entity: User) -> UserDTO: ...

    @abstractmethod
    def to_entity(self, dto: UserDTO) -> User: ...
