from uuid import UUID

from server_app.domain.errors import DomainError
from server_app.application.mappers.notifMapper import NotificationMapper
from server_app.application.data_transfer_objects.notification_dto import NotificationDTO
from server_app.application.ports.unitOfWork import UnitOfWork
from server_app.application.errors import (
    ApplicationError,
    NotFoundError,
    InternalError,
    ValidationError,
)


class GetNotificationUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, id: UUID) -> NotificationDTO:
        try:
            async with self.uow as uow:
                domain_result = await uow.notif_repo.getByID(id=id)
            if domain_result is None:
                raise NotFoundError(
                    message="Notification not found",
                    details={
                        "entity": "notification",
                        "id": id,
                    }
                )
            return NotificationMapper.to_dto(entity=domain_result)
        
        except DomainError as exc:
            raise ValidationError(
                message=exc.message,
                details=exc.details,
            ) from exc
        
        except ApplicationError:
            raise

        except Exception as exc:
            raise InternalError(
                message="Failed to get Notification",
                details={
                    "entity": "notification",
                    "id": id,
                },
            ) from exc