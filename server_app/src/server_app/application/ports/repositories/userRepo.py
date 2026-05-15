from abc import abstractmethod
from typing import List, Protocol
from uuid import UUID

from server_app.domain.entities.user import User


class UserRepo(Protocol):
    @abstractmethod
    async def create(self, user: User) -> User | None: ...

    @abstractmethod
    async def getByID(self, id: UUID) -> User | None: ...

    @abstractmethod
    async def getAll(self) -> List[User] | None: ...

    @abstractmethod
    async def update(self, user: User) -> User | None: ...

    @abstractmethod
    async def delete(self, id: UUID) -> None: ...
