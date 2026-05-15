from server_app.domain.enums.baseEnum import BaseEnum


class NotifStatus(str, BaseEnum):
    Pending = "Pending"
    Sent = "Sent"
    Failed = "Failed"
