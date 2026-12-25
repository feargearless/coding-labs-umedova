# лабораторная работа 4.1

# 1.
def rle_encode(data):
    """
    сжатие строки алгоритмом rle (run-length encoding).
    заменяет последовательности одинаковых символов на пару
    (количество повторений, символ).

    параметры:
    data (str): исходная строка

    возвращает:
    str: сжатая строка вида "3A2B1C"
    """
    # если строка пустая — возвращаем пустую
    if not data:
        return ""

    encoding = []
    i = 0
    n = len(data)

    # проходим по строке, считая длину серии одинаковых символов
    while i < n:
        count = 1
        # пока следующий символ совпадает с текущим — увеличиваем счётчик
        while i + 1 < n and data[i] == data[i + 1]:
            count += 1
            i += 1
        # добавляем пару "количество + символ"
        encoding.append(f"{count}{data[i]}")
        i += 1

    return "".join(encoding)


# 2. 
def rle_decode(data):
    """
    восстановление строки из rle-кода.

    параметры:
    data (str): сжатая строка вида "3A2B1C"

    возвращает:
    str: восстановленная исходная строка
    """
    if not data:
        return ""

    decoding = []
    i = 0
    n = len(data)

    while i < n:
        # собираем число (может быть многозначным)
        count = ""
        while i < n and data[i].isdigit():
            count += data[i]
            i += 1
        # после числа идёт символ
        if i < n:
            decoding.append(data[i] * int(count))
            i += 1

    return "".join(decoding)


# 3. 
def lzw_compress(uncompressed):
    """
    сжатие строки алгоритмом lzw (lempel-ziv-welch).
    динамически строит словарь повторяющихся последовательностей.

    параметры:
    uncompressed (str): исходная строка

    возвращает:
    list: список целочисленных кодов
    """
    if not uncompressed:
        return []

    # начальный размер словаря — 256 (все одиночные символы ascii)
    dict_size = 256
    dictionary = {chr(i): i for i in range(dict_size)}

    w = ""
    result = []

    for c in uncompressed:
        wc = w + c
        if wc in dictionary:
            # если фраза уже есть в словаре — продолжаем накапливать
            w = wc
        else:
            # иначе — записываем код текущей фразы
            result.append(dictionary[w])
            # добавляем новую фразу в словарь
            dictionary[wc] = dict_size
            dict_size += 1
            # начинаем новую фразу с текущего символа
            w = c

    # не забываем последнюю фразу
    if w:
        result.append(dictionary[w])

    return result


# 4. 
def lzw_decompress(compressed):
    """
    восстановление строки из lzw-кодов.
    словарь строится параллельно с декодированием.

    параметры:
    compressed (list): список целочисленных кодов

    возвращает:
    str: восстановленная исходная строка
    """
    if not compressed:
        return ""

    # начальный словарь — все одиночные символы ascii
    dict_size = 256
    dictionary = {i: chr(i) for i in range(dict_size)}

    # первый код обрабатываем отдельно
    w = chr(compressed.pop(0))
    result = [w]

    for k in compressed:
        if k in dictionary:
            entry = dictionary[k]
        elif k == dict_size:
            # особый случай: код ещё не в словаре
            entry = w + w[0]
        else:
            # некорректный код — ошибка
            raise ValueError(f"некорректный lzw-код: {k}")

        result.append(entry)
        # добавляем новую фразу в словарь
        dictionary[dict_size] = w + entry[0]
        dict_size += 1
        # сдвигаем текущую фразу
        w = entry

    return "".join(result)


# 6
def calculate_compression_ratio(original_size, compressed_size):
    """
    рассчитывает коэффициент сжатия.

    параметры:
    original_size (int): размер исходных данных в байтах
    compressed_size (int): размер сжатых данных в байтах

    возвращает:
    float: коэффициент сжатия (original / compressed)
           > 1 — сжатие есть, < 1 — данных стало больше
    """
    if compressed_size == 0:
        return 0.0
    return original_size / compressed_size


# 5
def main():
    """основная функция программы."""
    # исходная строка для варианта 4
    text = "ABCDEFGHABCDEFGHABCDEFGH"

    print("=" * 60)
    print("лабораторная работа 4.1")
    print("сжатие без потерь: rle и lzw (вариант 4)")
    print("=" * 60)

    print(f"\nисходная строка: {text}")
    print(f"длина исходной строки: {len(text)} символов")

    # 5. сжатие и восстановление rle
    print("\n--- алгоритм rle ---")

    rle_enc = rle_encode(text)
    rle_dec = rle_decode(rle_enc)

    print(f"rle-код: {rle_enc}")
    print(f"длина rle-кода: {len(rle_enc)} символов")
    print(f"декодирование rle: {rle_dec}")
    print(f"восстановление корректно: {rle_dec == text}")

    # 5. сжатие и восстановление lzw
    print("\n--- алгоритм lzw ---")

    lzw_enc = lzw_compress(text)
    # копия списка, т.к. lzw_decompress делает pop
    lzw_dec = lzw_decompress(lzw_enc.copy())

    print(f"lzw-коды: {lzw_enc}")
    print(f"количество кодов: {len(lzw_enc)}")
    # при 2 байтах на код (как в примере)
    lzw_size_bytes = len(lzw_enc) * 2
    print(f"длина lzw (в байтах, при 2 байтах на код): {lzw_size_bytes} байт")
    print(f"декодирование lzw: {lzw_dec}")
    print(f"восстановление корректно: {lzw_dec == text}")

    # 6. расчёт коэффициента сжатия
    print("\n--- коэффициент сжатия ---")

    # исходный размер — считаем в байтах (1 символ = 1 байт)
    original_size = len(text)

    # rle: каждый символ сжатой строки — 1 байт
    rle_size = len(rle_enc)

    # lzw: 2 байта на код
    lzw_size = lzw_size_bytes

    ratio_rle = calculate_compression_ratio(original_size, rle_size)
    ratio_lzw = calculate_compression_ratio(original_size, lzw_size)

    print(f"исходный размер: {original_size} байт")
    print(f"размер после rle: {rle_size} байт, коэффициент: {ratio_rle:.3f}")
    print(f"размер после lzw: {lzw_size} байт, коэффициент: {ratio_lzw:.3f}")

    # вывод
    print("\n" + "=" * 60)
    print("вывод:")
    print("=" * 60)

    if ratio_rle > ratio_lzw:
        best = "rle"
    elif ratio_lzw > ratio_rle:
        best = "lzw"
    else:
        best = "оба одинаково"

    print(f" для строки '{text}' лучший коэффициент сжатия показал: {best}")
    print(f" rle: {ratio_rle:.3f} (сжатие есть: {ratio_rle > 1})")
    print(f" lzw: {ratio_lzw:.3f} (сжатие есть: {ratio_lzw > 1})")
    print("=" * 60)


if __name__ == "__main__":
    main()
```
