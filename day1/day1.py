from collections import Counter
from math import prod
from pathlib import Path

def main() -> None:
    input_path = Path(__file__).with_name("input")
    numbers = map(int, input_path.read_text(encoding="utf-8").splitlines())
    frequencies = Counter(numbers)
    ranked_numbers = frequencies.most_common()

    most_frequent = [number for number, _ in ranked_numbers[:3]]
    least_frequent = [number for number, _ in ranked_numbers[-3:]]

    print(prod(most_frequent))
    print(prod(least_frequent))


if __name__ == "__main__":
    main()
