import matplotlib.pyplot as plt
from utils import get_random_color

def generate_advanced_floor(width, height, rooms):
    fig, ax = plt.subplots()

    layout = []
    x, y = 0, 0

    for room in rooms:

        if room == "Hall":
            w, h = width * 0.5, height * 0.5

        elif room == "Kitchen":
            w, h = width * 0.3, height * 0.3

        elif room == "Bedroom":
            w, h = width * 0.4, height * 0.4

        elif room == "Bathroom":
            w, h = width * 0.2, height * 0.2

        else:
            w, h = width * 0.3, height * 0.3

        rect = plt.Rectangle((x, y), w, h,
                             edgecolor='black',
                             facecolor=get_random_color())

        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, room, ha='center')

        # store for 3D
        layout.append((room, x, y, w, h))

        x += w
        if x > width:
            x = 0
            y += h

    # Doors & windows (simple lines)
    ax.plot([0, width], [0, 0], linewidth=3)  # entrance

    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_title("Advanced Floor Plan")

    return fig, layout