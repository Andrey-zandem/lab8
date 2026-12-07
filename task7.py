import logging


logging.basicConfig(level=logging.INFO)


def is_number(s: str) -> bool:
    try:
        float(s)
        return True
    except ValueError:
        return False


logging.info("Программа запущена")
name = input("Введите свое имя: ")
logging.info("Пользователь ввел данные")

if is_number(name):
    logging.error("Ошибка! Введено число")
else:
    print(f"Привет, {name}")
    logging.info("Приветствие выведено")
