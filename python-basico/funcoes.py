def list_media(arr: list[float]) -> float:
    if not arr:
        raise ValueError("Lista esta vazia!")

    length: int = len(arr)
    total: float = 0

    for val in arr:
        total += val

    media = total / length
    return media


def most_element(arr: list[float]) -> float:
    if not arr:
        raise ValueError("Lista de numeros nao pode estar vazia.")

    most = arr[0]

    for value in arr:
        most = max(most, value)

    return most


if __name__ == "__main__":
    print("--- list_media ---")
    print("[2, 15, 25, 58] => ", list_media([2, 15, 25, 58]))
    print("[1.38, 15.25, 87.03, 58] => ", list_media([1.38, 15.25, 87.03, 58]))
    print("[-5, 4.5] => ", list_media([-5, 4.5]))
    try:
        print("[] => ", list_media([]))
    except ValueError as erro:
        print("[] => erro:", erro)
    print("--- most_element ---")
    print(f"{most_element([2, 15, 25, 58])}")
    print(f"{most_element([-5, -2])}")
