import sys
signals = []
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if not line.startswith("("):
            continue
        parts = line.split()
        timestamp = float(parts[0].strip("()"))
        can_id, data_hex = parts[2].split("#")
        data = bytes.fromhex(data_hex)
        if can_id == "0CF00400":
            rpm = (data[3] + data[4] * 256) * 0.125
            signals.append((timestamp, "Engine speed (rpm)", rpm))
        elif can_id == "18FEF100":
            speed = (data[1] + data[2] * 256) / 256
            signals.append((timestamp, "Vehicle speed (km/h)", speed))
        elif can_id == "18FEEE00":
            temp = data[0] - 40
            signals.append((timestamp, "Coolant temp (C)", temp))
start = signals[0][0]
for t, name, value in signals:
    print(f"{t - start:5.2f} s  {name:22} {value}")
