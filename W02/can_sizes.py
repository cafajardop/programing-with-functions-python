import math

def volume(radius, height):
    return math.pi * radius**2 * height

def area(radius, height):
    return 2 * math.pi * radius * (radius + height)

def storage_eff(radius, height):
    return volume(radius, height) / area(radius, height)

def main():
    cans = [
        ("#1 Picnic", 6.83, 10.16),
        ("#1 Tall", 7.78, 11.91),
        ("#2", 8.73, 11.59),
        ("#2.5", 10.32, 11.91),
        ("#3 Cylinder", 10.79, 17.78),
        ("#5", 13.02, 14.29),
        ("#6Z", 5.40, 8.89),
        ("#8Z short", 6.83, 7.62),
        ("#10", 15.72, 17.78),
        ("#211", 6.83, 12.38),
        ("#300", 7.62, 11.27),
        ("#303", 8.10, 11.11)
    ]

    best_name = ""
    best_eff = 0

    for name, r, h in cans:
        eff = storage_eff(r, h)
        print(name, round(eff, 2))   # formato exacto del test

        if eff > best_eff:
            best_eff = eff
            best_name = name

    print("\nBest storage efficiency:", best_name, round(best_eff, 2))

main()