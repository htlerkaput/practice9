"""
main.py - Mickey's Clock Application
Displays current minutes and seconds using rotating Mickey Mouse hand images.
  - Right hand = minutes
  - Left hand  = seconds
Updates every second, synchronized with the system clock.
"""

import sys
import os
import pygame
from clock import Clock

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
WINDOW_WIDTH  = 600
WINDOW_HEIGHT = 600
FPS           = 30          # Render at 30 fps; time is checked every frame
BG_COLOR      = (255, 255, 255)

# Center of the clock face on screen
CENTER_X = WINDOW_WIDTH  // 2
CENTER_Y = WINDOW_HEIGHT // 2


# ---------------------------------------------------------------------------
# Helper – load image with a graceful fallback if the file is missing
# ---------------------------------------------------------------------------
def load_hand_image(path: str) -> pygame.Surface:
    """
    Load a PNG from *path*.  If the file does not exist, generate a simple
    rectangular placeholder so the program still runs without assets.
    """
    if os.path.exists(path):
        img = pygame.image.load(path).convert_alpha()
        return img
    else:
        # Fallback: draw a white rectangle with a dark outline as a hand
        surf = pygame.Surface((20, 120), pygame.SRCALPHA)
        surf.fill((30, 30, 30))
        pygame.draw.rect(surf, (200, 200, 200), surf.get_rect(), 2)
        print(f"[WARNING] Image not found: {path}. Using placeholder.")
        return surf


# ---------------------------------------------------------------------------
# draw_hand – rotate and blit a hand image centred on the clock face
# ---------------------------------------------------------------------------
def draw_hand(surface: pygame.Surface,
              hand_image: pygame.Surface,
              angle_deg: float,
              pivot: tuple) -> None:
    """
    Rotate *hand_image* by *angle_deg* degrees around its bottom-centre
    (the pivot / origin point), then draw it so that pivot lands on *pivot*.

    Parameters
    ----------
    surface    : target pygame surface
    hand_image : original (un-rotated) hand sprite
    angle_deg  : rotation in degrees (positive = counter-clockwise in pygame)
    pivot      : (x, y) screen position that acts as the rotation origin
    """
    # Rotate the original image (pygame rotates counter-clockwise)
    rotated = pygame.transform.rotate(hand_image, angle_deg)

    # We want the *bottom-centre* of the original image to stay at `pivot`.
    # 1. Find where the bottom-centre pixel is in the *rotated* image.
    orig_w, orig_h = hand_image.get_size()
    rot_w,  rot_h  = rotated.get_size()

    # Bottom-centre of original in its own coordinate space
    orig_bx = orig_w / 2
    orig_by = orig_h          # bottom edge

    # After rotation the bottom-centre moves; compute its new position.
    # Rotation is around the centre of the bounding box.
    cx, cy = orig_w / 2, orig_h / 2          # centre before rotation
    import math
    rad = math.radians(-angle_deg)           # pygame rotates CCW → negate
    dx, dy = orig_bx - cx, orig_by - cy      # vector from centre to bottom-ctr
    new_dx =  dx * math.cos(rad) - dy * math.sin(rad)
    new_dy =  dx * math.sin(rad) + dy * math.cos(rad)

    # Position of the bottom-centre in the rotated image's coordinate space
    rot_bx = rot_w / 2 + new_dx
    rot_by = rot_h / 2 + new_dy

    # Compute blit position so that rot_bx,rot_by lands on pivot
    blit_x = pivot[0] - rot_bx
    blit_y = pivot[1] - rot_by

    surface.blit(rotated, (blit_x, blit_y))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Mickey's Clock")
    clock_tick = pygame.time.Clock()

    # --- Load assets ---
    images_dir  = os.path.join(os.path.dirname(__file__), "images")
    hand_path   = os.path.join(images_dir, "mickey_hand.png")
    hand_image  = load_hand_image(hand_path)

    # Scale hand to a reasonable size if very large / very small
    MAX_HAND_HEIGHT = 200
    h_w, h_h = hand_image.get_size()
    if h_h > MAX_HAND_HEIGHT:
        scale = MAX_HAND_HEIGHT / h_h
        hand_image = pygame.transform.smoothscale(
            hand_image, (int(h_w * scale), MAX_HAND_HEIGHT)
        )

    # --- Font for displaying time as text ---
    font = pygame.font.SysFont("monospace", 36, bold=True)

    time_manager = Clock()
    pivot = (CENTER_X, CENTER_Y)

    running = True
    while running:
        # --- Event handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # --- Get current time ---
        minutes, seconds = time_manager.get_time()
        min_angle = time_manager.minutes_angle(minutes)
        sec_angle = time_manager.seconds_angle(seconds)

        # --- Draw background ---
        screen.fill(BG_COLOR)

        # Draw a simple clock face circle
        pygame.draw.circle(screen, (220, 220, 220), pivot, 220, 0)
        pygame.draw.circle(screen, (100, 100, 100), pivot, 220, 3)

        # Draw hour markers
        for i in range(60):
            import math
            angle_r = math.radians(i * 6 - 90)
            inner_r = 205 if i % 5 != 0 else 195
            outer_r = 218
            x1 = int(CENTER_X + inner_r * math.cos(angle_r))
            y1 = int(CENTER_Y + inner_r * math.sin(angle_r))
            x2 = int(CENTER_X + outer_r * math.cos(angle_r))
            y2 = int(CENTER_Y + outer_r * math.sin(angle_r))
            color = (80, 80, 80) if i % 5 == 0 else (160, 160, 160)
            width = 3 if i % 5 == 0 else 1
            pygame.draw.line(screen, color, (x1, y1), (x2, y2), width)

        # Draw hands:  minutes = right hand, seconds = left hand
        # (mirror the seconds hand horizontally to look like the left hand)
        right_hand = hand_image                                         # minutes
        left_hand  = pygame.transform.flip(hand_image, True, False)    # seconds

        draw_hand(screen, right_hand, min_angle, pivot)
        draw_hand(screen, left_hand,  sec_angle, pivot)

        # Centre dot
        pygame.draw.circle(screen, (50, 50, 50), pivot, 8)

        # Time label
        time_str = f"{minutes:02d}:{seconds:02d}"
        label = font.render(time_str, True, (40, 40, 40))
        screen.blit(label, (CENTER_X - label.get_width() // 2,
                             CENTER_Y + 240))

        pygame.display.flip()
        clock_tick.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
