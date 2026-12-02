from pathlib import Path
from collections import Counter
import math

script_dir = Path(__file__).parent
file_path = script_dir / "input"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
    freq = Counter(map(int, content.splitlines()))
    keys = [item for item, _count in freq.most_common(3)]
    result = math.prod(keys)
    print(result)

    least_common_keys = [item for item, _count in freq.most_common()[:-4:-1]]
    result = math.prod(least_common_keys)
    print(result)