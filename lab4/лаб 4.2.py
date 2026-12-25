# лабораторная работа 4.2
# данные: 001101, порождающий полином: x^4 + x^3 + 1 (11001)

# 1
def crc_division(dividend, divisor):
    """
    деление полиномов по модулю 2 (операция xor).

    параметры:
    dividend (str): делимое (строка из '0' и '1')
    divisor (str): делитель (строка из '0' и '1')

    возвращает:
    str: остаток от деления длиной len(divisor) - 1
    """
    dividend = list(dividend)
    divisor = list(divisor)
    d_len = len(divisor)

    # проходим по всем битам делимого
    for i in range(len(dividend) - d_len + 1):
        if dividend[i] == '1':
            for j in range(d_len):
                # операция xor для каждого бита
                dividend[i + j] = str(int(dividend[i + j]) ^ int(divisor[j]))

    # остаток — последние (d_len - 1) бит
    remainder = "".join(dividend[-(d_len - 1):])
    return remainder


# 2
def calculate_crc(data, generator):
    """
    формирует итоговое сообщение: данные + crc.

    параметры:
    data (str): исходные данные (биты)
    generator (str): порождающий полином (биты)

    возвращает:
    str: последовательность "данные + остаток"
    """
    r = len(generator) - 1
    # дописываем r нулей
    padded_data = data + "0" * r
    # вычисляем остаток
    remainder = crc_division(padded_data, generator)
    # возвращаем данные с добавленным остатком
    return data + remainder


# 5
def check_crc(received_data, generator):
    """
    проверяет принятую последовательность на наличие ошибок.

    параметры:
    received_data (str): принятая последовательность (данные + crc)
    generator (str): порождающий полином (биты)

    возвращает:
    tuple: (bool, str) — результат проверки и сообщение
    """
    remainder = crc_division(received_data, generator)
    if remainder == "0" * (len(generator) - 1):
        return True, "ошибок нет"
    else:
        return False, f"обнаружена ошибка (остаток: {remainder})"


# 3, 4, 5
def main():
    """основная функция программы."""
    # данные варианта 4
    data = "001101"
    # порождающий полином x^4 + x^3 + 1 => 11001
    gen = "11001"

    print("=" * 60)
    print("лабораторная работа 4.2")
    print("алгоритм crc (вариант 4)")
    print("=" * 60)

    print(f"\nисходные данные: {data}")
    print(f"порождающий полином: {gen}")

    # 3. расчёт crc
    tx_data = calculate_crc(data, gen)
    crc_part = tx_data[len(data):]
    print(f"\nвычисленный crc: {crc_part}")
    print(f"передаваемая последовательность (данные + crc): {tx_data}")

    # 4. имитация ошибки — инвертируем один бит (например, третий)
    rx_data = list(tx_data)
    error_pos = 2
    rx_data[error_pos] = '1' if rx_data[error_pos] == '0' else '0'
    rx_data = "".join(rx_data)
    print(f"\nпринятая последовательность (с ошибкой в позиции {error_pos + 1}): {rx_data}")

    # 5. проверка на приёмной стороне
    status, msg = check_crc(rx_data, gen)
    print(f"результат проверки (с ошибкой): {msg}")

    # проверка без ошибок
    status_clean, msg_clean = check_crc(tx_data, gen)
    print(f"результат проверки (без ошибок): {msg_clean}")

    print("\n" + "=" * 60)
    print("вывод:")
    print("=" * 60)
    print(f" crc для данных {data}: {crc_part}")
    print(f" итоговое сообщение: {tx_data}")
    print(f" при одиночной ошибке остаток не равен нулю — ошибка обнаружена")
    print("=" * 60)


if __name__ == "__main__":
    main()
```
