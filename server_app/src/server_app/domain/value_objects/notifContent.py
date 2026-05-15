from dataclasses import dataclass
from typing import Optional, final, List
from uuid import UUID


@final
@dataclass(frozen=True)
class NotifContent:
    subject: str
    body: str
    assignment_id: Optional[UUID] = None  # ID задания
    submission_id: Optional[UUID] = None  # ID решения
    studentsList: Optional[List] = None  # Список студентов сдавших / не сдавших задание
    deadline: Optional[str] = None  # Дата дедлайна
    grade: Optional[int] = None  # Оценка за решение
    feedback: Optional[str] = None  # Отзыв преподавателя
