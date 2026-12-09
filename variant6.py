"""Вариант 6: вычисление информационного объёма сообщения, задания 1–5."""

from math import ceil


def bits_per_symbol(alphabet_size: int) -> int:
    """Минимальное число бит для кодирования одного символа."""
    return (alphabet_size - 1).bit_length()


def bytes_per_record(length: int, alphabet_size: int) -> int:
    """Округляем размер одной записи до целого числа байт."""
    return ceil(length * bits_per_symbol(alphabet_size) / 8)


# 1. 12 символов в алфавите, 15 символов в пароле; 300 байт на 20 записей.
password_bytes_1 = bytes_per_record(15, 12)
answer_1 = 300 // 20 - password_bytes_1

# 2. 30 букв и 10 цифр, 5 символов в номере, 50 номеров.
answer_2 = 50 * bytes_per_record(5, 30 + 10)

# 3. При 12 битах на символ память ещё не превышает 23 МиБ.
# Первый подходящий размер символа — 13 бит, минимальный алфавит — 4097.
limit_3 = 23 * 1024 * 1024
for symbol_bits in range(1, 120):
    record_bytes = ceil(119 * symbol_bits / 8)
    if 125_300 * record_bytes > limit_3:
        answer_3 = 2 ** (symbol_bits - 1) + 1
        break

# 4. 26 латинских букв, пароль из 20 символов; 400 байт на 20 записей.
password_bytes_4 = bytes_per_record(20, 26)
answer_4 = 400 // 20 - password_bytes_4

# 5. 10 цифр + 52 буквы + 964 специальных символа = 1026 символов.
# Все 3000 записей должны поместиться в 1,5 МиБ; размер записи целый.
limit_5 = 3 * 1024 * 1024 // 2
max_record_bytes = limit_5 // 3000
answer_5 = max_record_bytes * 8 // bits_per_symbol(10 + 52 + 964)


if __name__ == "__main__":
    for number, answer in enumerate(
        (answer_1, answer_2, answer_3, answer_4, answer_5), start=1
    ):
        print(f"{number}) {answer}")
