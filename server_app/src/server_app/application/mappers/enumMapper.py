from server_app.domain.enums.notifStatus import NotifStatus
from server_app.domain.enums.notifType import NotifType
from server_app.application.errors import ValidationError


class EnumMapper:
    @staticmethod
    def map_notifType(notifType: str) -> NotifType:
        try:
            return NotifType(notifType)

        except ValueError:
            raise ValidationError(
                message="Unsupported notification type",
                details={
                    "notification type": notifType,
                    "allowed": NotifType.values(),
                },
            )

    @staticmethod
    def map_notifStatus(notifStatus: str) -> NotifStatus:
        try:
            return NotifStatus(notifStatus)

        except ValueError:
            raise ValidationError(
                message="Unsupported notification status",
                details={
                    "notification status": notifStatus,
                    "allowed": NotifStatus.values(),
                },
            )
