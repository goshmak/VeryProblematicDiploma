from abc import abstractmethod
from typing import List, Protocol
from uuid import UUID

from server_app.domain.entities.notification import Notification


class NotifRepo(Protocol):
    @abstractmethod
    async def create(self, notif: Notification) -> Notification | None: ...

    @abstractmethod
    async def getByID(self, id: UUID) -> Notification | None: ...

    @abstractmethod
    async def getAll(self) -> List[Notification] | None: ...

    @abstractmethod
    async def delete(self, id: UUID) -> None: ...
