def list_media(arr: list[float]) -> float:
    if not arr:
        raise ValueError("Lista esta vazia!")

    length: int = len(arr)
    total: float = 0

    for val in arr:
        total += val

    media = total / length
    return media


if __name__ == "__main__":
    print("[2, 15, 25, 58] => ", list_media([2, 15, 25, 58]))
    print("[1.38, 15.25, 87.03, 58] => ", list_media([1.38, 15.25, 87.03, 58]))
    print("[-5, 4.5] => ", list_media([-5, 4.5]))
    print("[] => ", list_media([]))
