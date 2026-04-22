"""
main.py - Moving Ball Game
A red ball (radius 25, i.e. 50×50 bounding box) on a white background.
Use the ARROW KEYS to move the ball 20 pixels per press.
The ball cannot leave the screen boundaries.
Press ESC or close the window to quit.
"""

import sys
import pygame
from ball import Ball

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
WINDOW_WIDTH  = 800
WINDOW_HEIGHT = 600
FPS           = 60

BALL_COLOR    = (220, 40,  40)    # red
BG_COLOR      = (255, 255, 255)   # white
TEXT_COLOR    = (80,  80,  80)

BALL_RADIUS   = 25
BALL_STEP     = 20                # pixels per arrow-key press


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Moving Ball")
    clock = pygame.time.Clock()

    # Font for on-screen instructions
    font = pygame.font.SysFont("menlo", 14)

    # Create ball at the centre of the screen
    ball = Ball(
        x=WINDOW_WIDTH  // 2,
        y=WINDOW_HEIGHT // 2,
        radius=BALL_RADIUS,
        step=BALL_STEP,
        screen_w=WINDOW_WIDTH,
        screen_h=WINDOW_HEIGHT,
    )

    running = True
    while running:
        clock.tick(FPS)

        # --- Event handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_UP:
                    ball.move_up()
                elif event.key == pygame.K_DOWN:
                    ball.move_down()
                elif event.key == pygame.K_LEFT:
                    ball.move_left()
                elif event.key == pygame.K_RIGHT:
                    ball.move_right()

        # --- Drawing ---
        screen.fill(BG_COLOR)

        # Draw the ball
        pygame.draw.circle(screen, BALL_COLOR, ball.position, ball.radius)

        # Subtle shadow / outline to make it pop on white
        pygame.draw.circle(screen, (180, 20, 20),
                           ball.position, ball.radius, 2)

        # HUD: position display
        pos_text = font.render(
            f"Position: ({ball.x}, {ball.y})   |   Arrow keys to move   |   ESC to quit",
            True, TEXT_COLOR
        )
        screen.blit(pos_text, (10, WINDOW_HEIGHT - 24))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
