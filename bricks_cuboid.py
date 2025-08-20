import csv
import os

# Cuboid dimensions (in meters)
cuboid_length = 2.0
cuboid_width = 1.0
cuboid_height = 0.5

# Brick dimensions (in meters)
brick_length = 0.2
brick_width = 0.1
brick_height = 0.1

# Generate placements
placements = []
brick_id = 1

z = 0.0
while z < cuboid_height - 1e-9:  # height layers
    y = 0.0
    while y < cuboid_width - 1e-9:
        x = 0.0
        while x < cuboid_length - 1e-9:
            # Alternate orientations layer by layer
            if int(z / brick_height) % 2 == 0:
                orientation = "X"
                placements.append((brick_id, round(x, 3), round(y, 3), round(z, 3), orientation))
                x += brick_length
            else:
                orientation = "Y"
                placements.append((brick_id, round(x, 3), round(y, 3), round(z, 3), orientation))
                x += brick_width
            brick_id += 1
        y += brick_width
    z += brick_height

# Save to CSV
script_dir = os.path.dirname(os.path.abspath(__file__))  # script's folder
output_file = os.path.join(script_dir, "brick_placements.csv")
#output_file = "brick_placements.csv"
with open(output_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Brick_ID", "X", "Y", "Z", "Orientation"])
    writer.writerows(placements)

print(f"Saved placement plan for {len(placements)} bricks → {output_file}")
