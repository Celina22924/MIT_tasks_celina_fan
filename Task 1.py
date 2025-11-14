
MODES = {
    "1": {"name": "Economy", "speed_kmh": 60, "distance_per_full_battery": 300},
    "2": {"name": "Normal", "speed_kmh": 90, "distance_per_full_battery": 200},
    "3": {"name": "Fast", "speed_kmh": 120, "distance_per_full_battery": 100},
}

def read_distance():
    while True:
        distance = input("Enter distance to destination (km): ").strip()
        try:
            distance = float(distance)
            if distance <= 0:
                print("Invalid input (must be > 0).")
                continue
            return distance
        except ValueError:
            print("Invalid input")


def read_mode():
    print("Driving modes:")
    print("1 - Economy (60 km/h)")
    print("2 - Normal (90 km/h)")
    print("3 - Fast (120 km/h)")
    mode = input("Select mode (1-3): ").strip()
    while mode not in {"1", "2", "3"}:
        print("Invalid input")
        mode = input("Select mode (1-3): ").strip()
    return mode


def main():
    distance_km = read_distance()
    mode = read_mode()
    spec = MODES[mode]
    battery_used_pct = (distance_km / spec["distance_per_full_battery"]) * 100
    time_taken = distance_km / spec["speed_kmh"]
    print("=== JOURNEY RESULT ===")
    if battery_used_pct > 100:
        print("Cannot reach destination")
        print("Not enough battery!")
    else:
        remaining = round(100 - battery_used_pct)
        print("Successfully arrived!")
        print(f"Distance traveled: {distance_km:g} km")
        print(f"Time taken: {time_taken:.2f} h")
        print(f"Remaining battery: {remaining}%")

if __name__ == "__main__":
    main()
