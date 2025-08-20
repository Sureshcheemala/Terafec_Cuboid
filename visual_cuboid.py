import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import csv

# Cuboid and brick dimensions
cuboid_length, cuboid_width, cuboid_height = 2.0, 1.0, 0.5
brick_length, brick_width, brick_height = 0.2, 0.1, 0.1

# Generate brick placements
bricks = []
z = 0.0
while z < cuboid_height - 1e-9:
    y = 0.0
    while y < cuboid_width - 1e-9:
        x = 0.0
        while x < cuboid_length - 1e-9:
            bricks.append([x, y, z])
            x += brick_length
        y += brick_width
    z += brick_height

# Track active bricks
active_bricks = [True] * len(bricks)

# Write initial CSV
def write_csv():
    with open("brick_placements.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["brick_id", "x", "y", "z", "active"])
        for i, (x, y, z) in enumerate(bricks):
            writer.writerow([i, x, y, z, active_bricks[i]])

write_csv()

# Function to draw a brick in 3D
def draw_brick(ax, x, y, z, color="red", alpha=0.8):
    vertices = [
        [x, y, z],
        [x + brick_length, y, z],
        [x + brick_length, y + brick_width, z],
        [x, y + brick_width, z],
        [x, y, z + brick_height],
        [x + brick_length, y, z + brick_height],
        [x + brick_length, y + brick_width, z + brick_height],
        [x, y + brick_width, z + brick_height],
    ]
    faces = [
        [vertices[0], vertices[1], vertices[2], vertices[3]],
        [vertices[4], vertices[5], vertices[6], vertices[7]],
        [vertices[0], vertices[1], vertices[5], vertices[4]],
        [vertices[2], vertices[3], vertices[7], vertices[6]],
        [vertices[1], vertices[2], vertices[6], vertices[5]],
        [vertices[4], vertices[7], vertices[3], vertices[0]],
    ]
    ax.add_collection3d(Poly3DCollection(faces, facecolors=color, linewidths=0.5, edgecolors="black", alpha=alpha))

# Redraw function
def redraw():
    ax1.cla(); ax2.cla(); ax3.cla()

    # Whole 3D view
    for i, (x, y, z) in enumerate(bricks):
        if active_bricks[i]:
            draw_brick(ax1, x, y, z, color="red")
    ax1.set_title("Whole Cuboid (3D View)")
    ax1.set_xlim(0, cuboid_length); ax1.set_ylim(0, cuboid_width); ax1.set_zlim(0, cuboid_height)

    # Front view (X-Z)
    for i, (x, y, z) in enumerate(bricks):
        if active_bricks[i]:
            ax2.add_patch(plt.Rectangle((x, z), brick_length, brick_height, facecolor="blue", edgecolor="black"))
    ax2.set_title("Front View (X-Z)")
    ax2.set_xlim(0, cuboid_length); ax2.set_ylim(0, cuboid_height)

    # Top view (X-Y)
    for i, (x, y, z) in enumerate(bricks):
        if active_bricks[i]:
            ax3.add_patch(plt.Rectangle((x, y), brick_length, brick_width, facecolor="green", edgecolor="black"))
    ax3.set_title("Top View (X-Y)")
    ax3.set_xlim(0, cuboid_length); ax3.set_ylim(0, cuboid_width)

    plt.draw()

# Handle mouse clicks
def onclick(event):
    if event.inaxes == ax1:  # Only clicks in 3D view count
        min_dist, target = float("inf"), None
        for i, (x, y, z) in enumerate(bricks):
            if active_bricks[i]:
                cx, cy, cz = x + brick_length/2, y + brick_width/2, z + brick_height/2
                dist = (event.xdata - cx)**2 + (event.ydata - cy)**2 if event.xdata and event.ydata else float("inf")
                if dist < min_dist:
                    min_dist, target = dist, i

        if target is not None:
            active_bricks[target] = False  # Delete brick
            write_csv()  # update CSV file
            redraw()

# Setup plots
fig = plt.figure(figsize=(15, 5))
ax1 = fig.add_subplot(131, projection="3d")
ax2 = fig.add_subplot(132)
ax3 = fig.add_subplot(133)

# Connect click event
fig.canvas.mpl_connect("button_press_event", onclick)

# Initial draw
redraw()
plt.show()
