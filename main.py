import os

LINE = "I renamed every variable to data2 because if everything is data2, nothing can be misnamed \u2014 I have eliminated naming bugs by eliminating names."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE))
