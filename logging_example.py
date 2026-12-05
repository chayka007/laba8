import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logger = logging.getLogger(__name__)


def divide(a, b):
    logger.info("Вызов divide(%s, %s)", a, b)
    try:
        result = a / b
    except ZeroDivisionError:
        logger.error("Попытка деления на ноль: a=%s, b=%s", a, b)
        raise
    logger.info("Результат: %s", result)
    return result


if __name__ == "__main__":
    divide(10, 2)
    try:
        divide(5, 0)
    except ZeroDivisionError:
        pass
