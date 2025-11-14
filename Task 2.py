import random

def generate_location(id):
    return {
        "id": id,
        "temp": random.randint(-80, -20),
        "radiation": random.randint(0, 100),
        "water": random.randint(0, 50),
        "density": random.randint(1, 5),  # fixed typo here
        "score": 0,
    }

def calculate_score(location):
    score = 100
    if location['radiation'] > 30:
        score -= (location['radiation'] - 30)
    score += (location['water'] * 2)
    if location["temp"] > -40:
        score += 5
    if location['density'] < 2 or location['density'] > 4:
        score -= 10
    return score

def generate_report(
    analyzed_locations,
    best_location,
    measurements,
    avg_temp,
    avg_density,
    avg_radiation,
    avg_water,
    min_radiation_location,
    max_temp_location,
    highest_score,
    high_water_locations,
):
    print("=== PLANETARY EXPLORATION REPORT ===")
    print(f"> Analyzed locations: {analyzed_locations}")
    print()
    print(f"> Best location: #{best_location + 1}")
    print(f" - Temperature: {measurements[best_location]['temp']}C")
    print(f" - Radiation: {measurements[best_location]['radiation']} units")
    print(f" - Water ice: {measurements[best_location]['water']}%")
    print(f" - Ground density: {measurements[best_location]['density']}")
    print(f" - Suitability score: {highest_score} points")
    print()
    print("> Area averages:")
    print(f" - Temperature: {avg_temp:.2f}C")
    print(f" - Radiation: {avg_radiation:.2f} units")
    print(f" - Water: {avg_water:.2f}%")
    print(f" - Density: {avg_density:.2f}")
    print()
    print("== Other information ==")
    print(
        f"- location #{max_temp_location['id'] + 1} "
        f"has the highest temperature of {max_temp_location['temp']}C"
    )
    print(
        f"- location #{min_radiation_location['id'] + 1} "
        f"has the lowest radiation of {min_radiation_location['radiation']} units"
    )
    print("> These locations have more than 30% water presence:")
    if not high_water_locations:
        print(" - None")
    else:
        for loc in high_water_locations:
            print(f" - location #{loc['id'] + 1}: {loc['water']}%")

def main():
    measurements = []
    analyzed_locations = 10

    high_water_locations = []
    min_radiation_location = {"id": 0, 'radiation': 100}
    max_temp_location = {"id": 0, "temp": -80}

    highest_score = 0
    best_location = 0

    for i in range(analyzed_locations):
        measurements.append(generate_location(i))

    for location in measurements:
        location["score"] = calculate_score(location)
        if location['temp'] > max_temp_location['temp']:
            max_temp_location["temp"] = location['temp']
            max_temp_location['id'] = location['id']
        if location['radiation'] < min_radiation_location['radiation']:
            min_radiation_location['radiation'] = location['radiation']
            min_radiation_location["id"] = location['id']
        if location['water'] > 30:
            high_water_locations.append({"id": location['id'], "water": location['water']})
        if location["score"] > highest_score:
            highest_score = location["score"]
            best_location = location['id']

    temps = [loc['temp'] for loc in measurements]
    radiations = [loc['radiation'] for loc in measurements]
    waters = [loc['water'] for loc in measurements]
    densities = [loc['density'] for loc in measurements]

    avg_temp = sum(temps) / analyzed_locations
    avg_radiation = sum(radiations) / analyzed_locations
    avg_water = sum(waters) / analyzed_locations
    avg_density = sum(densities) / analyzed_locations

    generate_report(
        analyzed_locations,
        best_location,
        measurements,
        avg_temp,
        avg_density,
        avg_radiation,
        avg_water,
        min_radiation_location,
        max_temp_location,
        highest_score,
        high_water_locations,
    )

if __name__ == "__main__":
    main()