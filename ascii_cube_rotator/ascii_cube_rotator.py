import os
import math
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def rotate(x, y, z, angle_x, angle_y, angle_z):
    # Rotation around X-axis
    temp_y = y * math.cos(angle_x) - z * math.sin(angle_x)
    temp_z = y * math.sin(angle_x) + z * math.cos(angle_x)
    y, z = temp_y, temp_z

    # Rotation around Y-axis
    temp_x = x * math.cos(angle_y) + z * math.sin(angle_y)
    temp_z = -x * math.sin(angle_y) + z * math.cos(angle_y)
    x, z = temp_x, temp_z

    # Rotation around Z-axis
    temp_x = x * math.cos(angle_z) - y * math.sin(angle_z)
    temp_y = x * math.sin(angle_z) + y * math.cos(angle_z)
    x, y = temp_x, temp_y

    return x, y, z

def project(x, y, z, screen_width=80, screen_height=40, fov=60, distance=4):
    factor = fov / (distance + z)
    x_proj = int(screen_width / 2 + x * factor * 2)
    y_proj = int(screen_height / 2 + y * factor)
    return x_proj, y_proj

def main():
    angle_x = angle_y = angle_z = 0
    cube_points = [
        (-1, -1, -1),
        ( 1, -1, -1),
        ( 1,  1, -1),
        (-1,  1, -1),
        (-1, -1,  1),
        ( 1, -1,  1),
        ( 1,  1,  1),
        (-1,  1,  1),
    ]

    edges = [
        (0,1), (1,2), (2,3), (3,0),
        (4,5), (5,6), (6,7), (7,4),
        (0,4), (1,5), (2,6), (3,7)
    ]

    while True:
        clear()
        points_2d = []

        for x, y, z in cube_points:
            rx, ry, rz = rotate(x, y, z, angle_x, angle_y, angle_z)
            px, py = project(rx, ry, rz)
            points_2d.append((px, py))

        # Draw frame buffer
        frame = [[" " for _ in range(80)] for _ in range(40)]

        for edge in edges:
            p1 = points_2d[edge[0]]
            p2 = points_2d[edge[1]]

            # Simple line drawing
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            steps = max(abs(dx), abs(dy))

            for i in range(steps):
                x = int(p1[0] + dx * i / steps)
                y = int(p1[1] + dy * i / steps)
                if 0 <= x < 80 and 0 <= y < 40:
                    frame[y][x] = "#"

        for row in frame:
            print("".join(row))

        angle_x += 0.05
        angle_y += 0.03
        angle_z += 0.02

        time.sleep(0.02)

if __name__ == "__main__":
    main()
