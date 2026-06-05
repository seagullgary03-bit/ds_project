
import pandas as pd

print("DS Project Running...")

# 创建简单数据
data = {
    "name": ["A", "B", "C"],
    "score": [85, 90, 78]
}

df = pd.DataFrame(data)
print(df)
print("Average score:", df["score"].mean())

