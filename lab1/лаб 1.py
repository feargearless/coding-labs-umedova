# лабораторная работа 1

import math
import heapq


def shannon_entropy(probabilities):
    """
    расчёт энтропии шеннона.

    параметры:
    probabilities (list): список вероятностей символов

    возвращает:
    float: энтропия источника в битах
    """
    # сумма p * log2(p) только для p > 0
    return -sum(p * math.log2(p) for p in probabilities if p > 0)


def self_information(p):
    """
    расчёт собственной информации символа.

    параметры:
    p (float): вероятность символа

    возвращает:
    float: собственная информация в битах
    """
    # если вероятность 0 — информация бесконечна
    return -math.log2(p) if p > 0 else float('inf')


def huffman_code(symbols, probabilities):
    """
    построение кода хаффмана для заданного распределения вероятностей.

    параметры:
    symbols (list): список символов алфавита
    probabilities (list): список вероятностей (та же длина)

    возвращает:
    dict: словарь {символ: код}
    """
    # создаём кучу узлов: (вероятность, индекс, символ/узел)
    heap = []
    for i, (sym, prob) in enumerate(zip(symbols, probabilities)):
        heapq.heappush(heap, (prob, i, sym))

    # строим дерево, пока в куче больше одного узла
    while len(heap) > 1:
        prob1, idx1, node1 = heapq.heappop(heap)
        prob2, idx2, node2 = heapq.heappop(heap)
        # новый узел — кортеж из двух дочерних
        new_node = (node1, node2)
        heapq.heappush(heap, (prob1 + prob2, idx1, new_node))

    # извлекаем корень дерева
    _, _, root = heap[0]

    # рекурсивный обход дерева для получения кодов
    codes = {}

    def traverse(node, code):
        # если узел — строка, значит это символ
        if isinstance(node, str):
            codes[node] = code
        else:
            # иначе это внутренний узел с двумя детьми
            traverse(node[0], code + '0')
            traverse(node[1], code + '1')

    traverse(root, "")
    return codes


def main():
    """основная функция программы."""
    # данные варианта (из примера варианта 0)
    symbols = ['A', 'B', 'C', 'D']
    probabilities = [0.40, 0.30, 0.20, 0.10]

    print("=" * 60)
    print("лабораторная работа №1")
    print("расчёт информационных характеристик источника")
    print("=" * 60)

    # 1. собственная информация
    print("\n1. собственная информация символов:")
    print("-" * 40)
    for sym, p in zip(symbols, probabilities):
        I = self_information(p)
        print(f" {sym}: P = {p:.2f}, I = {I:.3f} бит")

    # 2. энтропия источника
    H = shannon_entropy(probabilities)
    print(f"\n2. энтропия источника:")
    print(f" H(X) = {H:.3f} бит/сообщение")

    # 3. максимальная энтропия
    n = len(symbols)
    H_max = math.log2(n)
    print(f"\n3. максимальная энтропия:")
    print(f" H_max = log2({n}) = {H_max:.3f} бит/сообщение")

    # 4. избыточность источника
    R = 1 - H / H_max
    print(f"\n4. избыточность источника:")
    print(f" R = {R:.3f} = {R * 100:.1f}%")

    # 5. код хаффмана
    print("\n5. код хаффмана:")
    print("-" * 40)
    codes = huffman_code(symbols, probabilities)

    # сортируем символы по убыванию вероятности для вывода
    table = sorted(zip(symbols, probabilities), key=lambda x: -x[1])
    print(f"{'символ':<8} {'вероятность':<12} {'код':<12} {'длина':<8}")
    print("-" * 40)
    total_len = 0
    for sym, p in table:
        code = codes[sym]
        length = len(code)
        total_len += p * length
        print(f"{sym:<8} {p:<12.2f} {code:<12} {length:<8}")

    # 6. средняя длина кодового слова
    print(f"\n6. средняя длина кодового слова:")
    print(f" L_cp = {total_len:.3f} бит")

    # 7. эффективность кода
    efficiency = H / total_len
    print(f"\n7. эффективность кода:")
    print(f" η = {efficiency:.3f} = {efficiency * 100:.1f}%")

    # 8. вывод
    print("\n" + "=" * 60)
    print("вывод:")
    print(f" энтропия источника H(X) = {H:.3f} бит/сообщение")
    print(f" средняя длина кода хаффмана L_cp = {total_len:.3f} бит")
    print(f" эффективность кода η = {efficiency * 100:.1f}%")
    print(f" код хаффмана обеспечивает сжатие на {100 - efficiency * 100:.1f}%")
    print(" по сравнению с равномерным кодированием (2 бита на символ).")
    print("=" * 60)


if __name__ == "__main__":
    main()
