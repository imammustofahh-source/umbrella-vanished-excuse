import os

ENTRY = (
    "I, Marta's umbrella, hid in Bus 47's lost-property cage through "
    "Tuesday's storm—she'd lent me to her ex, and I refuse custody swaps."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
