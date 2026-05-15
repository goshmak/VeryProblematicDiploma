from abc import abstractmethod
from typing import Protocol

from server_app.application.data_transfer_objects.user_dto import UserDTO


class SerializationMapper(Protocol):
    @abstractmethod
    def to_dict(self, dto: UserDTO) -> dict: ...

    @abstractmethod
    def from_dict(self, data: dict) -> UserDTO: ...
