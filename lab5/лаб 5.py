# лабораторная работа 5

import hashlib
import hmac

# секретный ключ для mac (известен только отправителю и получателю)
SECRET_KEY = b'super_secret_ship_key'


# 1
def create_message(ship_id, coord, course):
    """
    формирует сообщение ais из id судна, координат и курса.

    параметры:
    ship_id (str): идентификатор судна
    coord (str): координаты
    course (str): курс

    возвращает:
    str: сформированное сообщение
    """
    return f"ID:{ship_id} | COORD:{coord} | COURSE:{course}"


# 2
def compute_hash(message):
    """
    вычисляет sha-256 хэш сообщения.

    параметры:
    message (str): сообщение

    возвращает:
    str: хэш в шестнадцатеричном виде
    """
    return hashlib.sha256(message.encode('utf-8')).hexdigest()


# 7
def compute_mac(message, key):
    """
    вычисляет имитовставку (mac) с использованием hmac и sha-256.

    параметры:
    message (str): сообщение
    key (bytes): секретный ключ

    возвращает:
    str: mac в шестнадцатеричном виде
    """
    return hmac.new(key, message.encode('utf-8'), hashlib.sha256).hexdigest()


# 5
def verify_hash(message, expected_hash):
    """
    проверяет соответствие хэша сообщения ожидаемому значению.

    параметры:
    message (str): принятое сообщение
    expected_hash (str): ожидаемый хэш

    возвращает:
    bool: True если хэш совпадает, иначе False
    """
    return hmac.compare_digest(compute_hash(message), expected_hash)


# 7
def verify_mac(message, expected_mac, key):
    """
    проверяет соответствие mac сообщения ожидаемому значению.

    параметры:
    message (str): принятое сообщение
    expected_mac (str): ожидаемый mac
    key (bytes): секретный ключ

    возвращает:
    bool: True если mac совпадает, иначе False
    """
    return hmac.compare_digest(compute_mac(message, key), expected_mac)


def main():
    """основная функция программы."""
    # данные варианта 4
    ship_id = "777888999"
    orig_coord = "20°30'S, 150°45'E"
    course = "135"

    # 1. исходное сообщение
    message = create_message(ship_id, orig_coord, course)
    print("=" * 60)
    print("лабораторная работа 5")
    print("защита навигационных сообщений ais (вариант 4)")
    print("=" * 60)
    print(f"\nисходное сообщение: {message}")

    # 2. хэш исходного сообщения
    orig_hash = compute_hash(message)
    print(f"хэш sha-256: {orig_hash}")

    # 3. передача по каналу связи
    tx_packet = {"msg": message, "hash": orig_hash}
    print(f"\nпакет передан: {tx_packet['msg']}")

    # 4. злоумышленник подменяет координаты
    forged_coord = "21°00'S, 151°00'E"
    forged_message = create_message(ship_id, forged_coord, course)
    print(f"\n[атака] подменённое сообщение: {forged_message}")

    # 5. проверка хэша: вариант, когда злоумышленник не пересчитал хэш
    forged_packet_keep_hash = {"msg": forged_message, "hash": orig_hash}
    rx_msg = forged_packet_keep_hash["msg"]
    rx_hash = forged_packet_keep_hash["hash"]

    print("\n--- проверка хэша (злоумышленник оставил старый хэш) ---")
    if verify_hash(rx_msg, rx_hash):
        print("хэш совпадает")
    else:
        print("хэш не совпадает — подмена обнаружена")

    # 5. проверка хэша: злоумышленник пересчитал хэш
    attacker_hash = compute_hash(forged_message)
    forged_packet_new_hash = {"msg": forged_message, "hash": attacker_hash}

    print("\n--- проверка хэша (злоумышленник пересчитал хэш) ---")
    rx_msg2 = forged_packet_new_hash["msg"]
    rx_hash2 = forged_packet_new_hash["hash"]
    if verify_hash(rx_msg2, rx_hash2):
        print("хэш совпадает — подмена не обнаружена")
    else:
        print("хэш не совпадает — подмена обнаружена")

    # 6. вывод по хэшу
    print("\nвывод: одного sha-256 недостаточно, так как злоумышленник")
    print("может пересчитать хэш для подменённого сообщения.")

    # 7. добавление mac на основе секретного ключа
    orig_mac = compute_mac(message, SECRET_KEY)
    print(f"\nmac исходного сообщения: {orig_mac}")

    # злоумышленник не знает ключ, поэтому оставляет старый mac
    forged_packet_with_mac = {
        "msg": forged_message,
        "hash": attacker_hash,
        "mac": orig_mac
    }

    print("\n--- проверка mac на приёмной стороне ---")
    rx_msg3 = forged_packet_with_mac["msg"]
    rx_mac3 = forged_packet_with_mac["mac"]

    if verify_mac(rx_msg3, rx_mac3, SECRET_KEY):
        print("mac совпадает")
    else:
        print("mac не совпадает — подмена обнаружена, пакет отброшен")

    # проверка корректного пакета без атаки
    print("\n--- проверка корректного пакета ---")
    if verify_mac(message, orig_mac, SECRET_KEY):
        print("mac совпадает — пакет принят")
    else:
        print("mac не совпадает")

    print("\n" + "=" * 60)
    print("вывод:")
    print("=" * 60)
    print(" хэш sha-256 позволяет обнаружить подмену только если")
    print(" злоумышленник не пересчитал хэш.")
    print(" mac на секретном ключе гарантированно обнаруживает")
    print(" подмену, так как без ключа злоумышленник не может")
    print(" вычислить правильный mac.")
    print("=" * 60)


if __name__ == "__main__":
    main()
