import os
line = "Sorry I dropped your call — I panicked when you said 'per my last email' and hid behind the microwave."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
