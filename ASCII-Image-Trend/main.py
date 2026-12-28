
import pygame
import cv2
import random
import math
import os
import sys


# ==========================================
# SETTINGS
# ==========================================

WINDOW_WIDTH = 750
WINDOW_HEIGHT = 500

IMAGE_PATH = "assets/input.jpeg"

FONT_SIZE = 7
BACKGROUND = (10, 10, 18)
INK = (220, 220, 220)

RAMP = " .:-=+*#%@"

HOLD_DURATION = 0.4
REASSEMBLE_DURATION = 5.0

FPS = 60


# ==========================================
# LOAD AND PREPARE IMAGE
# ==========================================


def load_image(font):

    if not os.path.exists(IMAGE_PATH):
        print("ERROR: Image not found:", IMAGE_PATH)
        sys.exit()

    image = cv2.imread(IMAGE_PATH)

    if image is None:
        print("ERROR: Could not read image.")
        sys.exit()

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    char_width = font.size("A")[0]
    char_height = font.get_height()

    # Available ASCII grid dimensions
    max_cols = WINDOW_WIDTH // char_width
    max_rows = WINDOW_HEIGHT // char_height

    original_height, original_width = gray.shape

    # Account for the non-square shape of ASCII characters
    image_aspect = (
        original_width / original_height
    )

    cell_aspect = char_width / char_height

    # Fit the complete image without cropping or stretching
    if image_aspect > (max_cols * cell_aspect / max_rows):

        cols = max_cols
        rows = max(1, round(
            cols * cell_aspect / image_aspect
        ))

    else:

        rows = max_rows
        cols = max(1, round(
            rows * image_aspect / cell_aspect
        ))

    gray = cv2.resize(
        gray,
        (cols, rows),
        interpolation=cv2.INTER_AREA
    )

    return gray, cols, rows


# ==========================================
# IMAGE TO ASCII
# ==========================================

def convert_to_ascii(gray):

    ascii_art = []

    for row in gray:

        line = ""

        for pixel in row:

            index = int(
                pixel / 255 * (len(RAMP) - 1)
            )

            line += RAMP[index]

        ascii_art.append(line)

    return ascii_art


# ==========================================
# CREATE ASCII PARTICLES
# ==========================================

def create_particles(ascii_art, font):

    particles = []

    char_width = font.size("A")[0]
    char_height = font.get_height()

    rows = len(ascii_art)
    cols = len(ascii_art[0])

    for row_index, line in enumerate(ascii_art):

        for col_index, char in enumerate(line):

            # Preserve empty characters as part of the image grid
            if char == " ":
                continue

            grid_width = cols * char_width
            grid_height = rows * char_height

            offset_x = (WINDOW_WIDTH - grid_width) // 2
            offset_y = (WINDOW_HEIGHT - grid_height) // 2

            target_x = offset_x + col_index * char_width
            target_y = offset_y + row_index * char_height

            # Scatter each character away from its target
            angle = random.uniform(0, math.pi * 2)

            distance = random.uniform(120, 420)

            scatter_x = (
                target_x + math.cos(angle) * distance
            )

            scatter_y = (
                target_y + math.sin(angle) * distance
            )

            # Characters return in a staggered sequence
            order = row_index * cols + col_index

            delay = (
                order / (rows * cols) * 2.0
                + random.uniform(0, 0.10)
            )

            original_surface = font.render(
                char,
                True,
                INK
            )

            particles.append({

                "target": (target_x, target_y),

                "scatter": (scatter_x, scatter_y),

                "delay": delay,

                "original": original_surface

            })

    return particles


# ==========================================
# ANIMATION
# ==========================================

def ease_out(t):

    return 1 - (1 - t) ** 3


def draw_particles(screen, particles, elapsed):

    screen.fill(BACKGROUND)

    for particle in particles:

        target_x, target_y = particle["target"]

        scatter_x, scatter_y = particle["scatter"]

        delay = particle["delay"]

        # Each particle has its own return time
        progress = (
            elapsed - HOLD_DURATION - delay
        ) / REASSEMBLE_DURATION

        progress = max(0.0, min(1.0, progress))

        progress = ease_out(progress)

        # Move from scattered position to original position
        x = scatter_x + (
            target_x - scatter_x
        ) * progress

        y = scatter_y + (
            target_y - scatter_y
        ) * progress

        # Lock completed characters into their final positions
        if elapsed >= (
            HOLD_DURATION + delay + REASSEMBLE_DURATION
        ):

            x = target_x
            y = target_y

        screen.blit(
            particle["original"],
            (round(x), round(y))
        )


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
    )

    pygame.display.set_caption(
        "ASCII Image - One Time Reassembly"
    )

    clock = pygame.time.Clock()

    font = pygame.font.SysFont(
        "Consolas",
        FONT_SIZE,
        bold=True
    )

    print("\nLoading image...")

    gray, cols, rows = load_image(font)

    ascii_art = convert_to_ascii(gray)

    particles = create_particles(
        ascii_art,
        font
    )

    print("ASCII conversion completed.")
    print("Window:", WINDOW_WIDTH, "x", WINDOW_HEIGHT)
    print("ASCII grid:", cols, "x", rows)
    print("Total particles:", len(particles))

    print("\nControls:")
    print("SPACE = Pause / Resume")
    print("R     = Replay animation")
    print("ESC   = Exit")

    # Start with the characters scattered
    elapsed = 0.0

    paused = False
    running = True

    complete_time = (
        HOLD_DURATION
        + 2.0
        + REASSEMBLE_DURATION
    )

    while running:

        dt = clock.tick(FPS) / 1000.0

        # ==================================
        # EVENTS
        # ==================================

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    running = False

                elif event.key == pygame.K_SPACE:

                    paused = not paused

                elif event.key == pygame.K_r:

                    # Replay only when requested
                    elapsed = 0.0

        # ==================================
        # UPDATE ANIMATION
        # ==================================

        if not paused and elapsed < complete_time:

            elapsed += dt

        # ==================================
        # DRAW
        # ==================================

        draw_particles(
            screen,
            particles,
            elapsed
        )

        pygame.display.flip()

    pygame.quit()


# ==========================================
# START
# ==========================================

if __name__ == "__main__":

    main()
