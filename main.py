line = "Nine more minutes, please — Future Me already agreed to skip breakfast, run for the bus, and hate Present Me quietly so nobody else has to."
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
except OSError:
    pass
print(line)
