from server_app.domain.enums.baseEnum import BaseEnum


class NotifType(str, BaseEnum):
    NewTask = "NewTask"
    SubmChecked = "SubmChecked"
    DeadlineForStudent = "DeadlineForStudent"
    DeadlineForTeacher = "DeadlineForTeacher"
