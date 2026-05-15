from typing import Protocol

from server_app.src.server_app.application.ports.repositories.notifRepo import NotifRepo
from server_app.src.server_app.application.ports.repositories.userRepo import UserRepo


class UnitOfWork(Protocol):
    notif_repo: NotifRepo
    user_repo: UserRepo

    async def __aenter__(self) -> "UnitOfWork": ...
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None: ...
    async def commit(self) -> None: ...
    async def rollBack(self) -> None: ...
