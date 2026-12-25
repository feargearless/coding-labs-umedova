# лабораторная работа 6

import zlib
from cryptography.fernet import Fernet


# 3
def calculate_crc32(data):
    """
    вычисляет контрольную сумму crc-32 для байтовых данных.

    параметры:
    data (bytes): данные для расчёта crc

    возвращает:
    int: значение crc-32
    """
    return zlib.crc32(data)


# 1
def compress_message(message):
    """
    сжимает строковое сообщение алгоритмом zlib (lzw-подобный).

    параметры:
    message (str): исходное сообщение

    возвращает:
    bytes: сжатые данные
    """
    return zlib.compress(message.encode('utf-8'))


# 2
def encrypt_data(data, key):
    """
    шифрует данные симметричным алгоритмом aes через fernet.

    параметры:
    data (bytes): данные для шифрования
    key (bytes): ключ fernet

    возвращает:
    bytes: зашифрованные данные (токен fernet)
    """
    cipher = Fernet(key)
    return cipher.encrypt(data)


# 2
def decrypt_data(data, key):
    """
    расшифровывает данные fernet.

    параметры:
    data (bytes): зашифрованные данные
    key (bytes): ключ fernet

    возвращает:
    bytes: расшифрованные данные
    """
    cipher = Fernet(key)
    return cipher.decrypt(data)


# 4
def tamper_data(data):
    """
    вносит одиночное искажение в один байт шифротекста (xor 0xff).

    параметры:
    data (bytes): исходные байты (шифротекст)

    возвращает:
    bytes: искажённые байты
    """
    tampered = bytearray(data)
    # инвертируем последний байт (имитация ошибки в канале)
    tampered[-1] = tampered[-1] ^ 0xFF
    return bytes(tampered)


# 6
def reconstruct_message(encrypted_data, key, expected_crc):
    """
    проверяет crc и восстанавливает исходное сообщение.

    параметры:
    encrypted_data (bytes): принятые данные (возможно, с ошибкой)
    key (bytes): ключ fernet
    expected_crc (int): ожидаемое значение crc-32

    возвращает:
    tuple: (bool, str) — статус успеха и сообщение
    """
    received_crc = calculate_crc32(encrypted_data)

    # 5. проверка crc
    if received_crc != expected_crc:
        return False, f"ошибка: crc не совпадает! получено {received_crc}, ожидалось {expected_crc}. требуется повторная передача."

    # если crc совпал — расшифровываем и декомпрессируем
    try:
        decrypted = decrypt_data(encrypted_data, key)
        decompressed = zlib.decompress(decrypted).decode('utf-8')
        return True, decompressed
    except Exception as e:
        return False, f"ошибка расшифровки/декомпрессии: {e}"


# 1-6. полный цикл обработки сообщения
def main():
    """основная функция программы."""
    # данные варианта 4 (соответствуют практикам 8.1 и лр 5)
    ship_id = "777888999"
    lat = "-20.5"       # 20°30'S
    lon = "150.75"      # 150°45'E
    course = "135"
    speed = "12.5"
    status = "UNDERWAY"

    # 1. исходное сообщение
    original_msg = (
        f"ID:{ship_id} | LAT:{lat} | LON:{lon} | "
        f"COURSE:{course} | SPEED:{speed} | STATUS:{status}"
    )

    print("=" * 60)
    print("лабораторная работа 6")
    print("комплексная защита навигационных данных (вариант 4)")
    print("=" * 60)
    print(f"\nисходное сообщение:\n{original_msg}")
    print(f"длина исходного сообщения: {len(original_msg)} байт")

    # 1. сжатие
    compressed = compress_message(original_msg)
    print(f"\nсжатый размер (zlib): {len(compressed)} байт")

    # 2. шифрование
    key = Fernet.generate_key()
    encrypted = encrypt_data(compressed, key)
    print(f"зашифрованный размер (fernet): {len(encrypted)} байт")

    # 3. вычисление crc-32 зашифрованного блока
    crc_orig = calculate_crc32(encrypted)
    print(f"crc-32 шифротекста: {crc_orig}")

    # сценарий без ошибки
    print("\n--- сценарий 1: передача без ошибок ---")
    ok, result = reconstruct_message(encrypted, key, crc_orig)
    if ok:
        print("crc совпадает. расшифровка и декомпрессия выполнены.")
        print(f"восстановленное сообщение:\n{result}")
        print(f"сообщение совпадает с исходным: {result == original_msg}")
    else:
        print(result)

    # 4. сценарий с искажением одного байта
    print("\n--- сценарий 2: передача с искажением одного байта ---")
    tampered = tamper_data(encrypted)
    print(f"внесено искажение в последний байт шифротекста")

    # 5. проверка crc на приёмной стороне
    ok, result = reconstruct_message(tampered, key, crc_orig)
    if ok:
        print("crc совпадает. расшифровка выполнена.")
        print(f"восстановленное сообщение:\n{result}")
    else:
        print(result)

    # 6. вывод
    print("\n" + "=" * 60)
    print("вывод:")
    print("=" * 60)
    print(" сжатие уменьшает объём данных перед шифрованием.")
    print(" шифрование fernet (aes) обеспечивает конфиденциальность.")
    print(" crc-32 позволяет обнаружить искажение шифротекста в канале.")
    print(" при одиночной ошибке crc не совпадает — пакет отбрасывается")
    print(" и запрашивается повторная передача.")
    print("=" * 60)


if __name__ == "__main__":
    main()
