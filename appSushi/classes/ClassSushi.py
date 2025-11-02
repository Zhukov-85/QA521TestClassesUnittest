class SushiError(Exception):
    def __init__(self, message, sushi):
        super().__init__(message)
        self.sushi = sushi


class TooFewRiceError(SushiError):
    def __init__(self, message, sushi, rice):
        super().__init__(message, sushi)
        self.rice = rice


class TooMuchRiceError(SushiError):
    def __init__(self, message, sushi, rice):
        super().__init__(message, sushi)
        self.rice = rice


def make_sushi(menu, sushi, rice):
    if sushi not in menu:
        raise SushiError('Ошибка: Позиции нет в меню!!!', sushi)
    if rice < 50:
        raise TooFewRiceError('Ошибка: Слишком мало риса!!!', sushi, rice)
    if rice > 100:
        raise TooMuchRiceError('Ошибка: Слишком много риса!!!', sushi, rice)

    return f'Ваш заказ: {sushi} готов.'
