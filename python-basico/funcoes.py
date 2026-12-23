def list_media(arr: list[float]) -> float:
    length: int = len(arr)
    total: float = 0

    for val in arr:
        total += val

    media = total / length
    return media


if __name__ == "__main__":
    print(list_media([2, 15, 25, 58]))
    print(list_media([1.38, 15.25, 25.03, 58]))
