

class DecisionError(Exception):
    """Рішення моделі неможливо виконати: невалідний JSON, невідома дія, хибні аргументи."""


class LLMError(Exception):
    """Виклик моделі не вдався: мережа, квота, ключ або назва моделі."""

    def __init__(self, message: str, transient: bool = False) -> None:
        super().__init__(message)
        self.transient = transient  # True: є сенс повторити виклик
