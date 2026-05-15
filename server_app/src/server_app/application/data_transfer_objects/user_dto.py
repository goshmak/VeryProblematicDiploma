from dataclasses import dataclass
from datetime import datetime
from typing import final
from uuid import UUID


@final
@dataclass(frozen=True)
class UserDTO:
    id: UUID
    createdAt: datetime
    updatedAt: datetime
    email: str = ""
    messengerID: str = ""
    is_email: bool = False
    is_messenger: bool = False
