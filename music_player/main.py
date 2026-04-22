"""
main.py - Music Player with Keyboard Controller
Controls:
  P  - Play / Resume
  S  - Stop
  N  - Next track
  B  - Previous (Back) track
  Q  - Quit
"""

import sys
import os
import pygame
from player import MusicPlayer

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
WINDOW_WIDTH  = 560
WINDOW_HEIGHT = 400
FPS           = 30

# Colour palette
BG_COLOR      = (18,  18,  30)
PANEL_COLOR   = (30,  30,  50)
ACCENT        = (100, 200, 255)
TEXT_COLOR    = (230, 230, 230)
MUTED         = (120, 120, 160)
BUTTON_ACTIVE = (60,  180, 120)
BUTTON_STOP   = (200, 80,  80)

MUSIC_DIR = os.path.join(os.path.dirname(__file__), "music")


# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------
def draw_rounded_rect(surface, color, rect, radius=12):
    pygame.draw.rect(surface, color, rect, border_radius=radius)


def render_text(surface, font, text, color, x, y, center=False):
    img = font.render(text, True, color)
    if center:
        x -= img.get_width() // 2
    surface.blit(img, (x, y))
    return img.get_width()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("🎵 Music Player")
    clock = pygame.time.Clock()

    # Fonts
    font_title  = pygame.font.SysFont("menlo", 22, bold=True)
    font_track  = pygame.font.SysFont("menlo", 16)
    font_small  = pygame.font.SysFont("menlo", 13)
    font_key    = pygame.font.SysFont("menlo", 14, bold=True)

    # --- Set up player and load tracks ---
    player = MusicPlayer()
    if os.path.isdir(MUSIC_DIR):
        player.load_directory(MUSIC_DIR)

    # Friendly status message shown when nothing is loaded
    no_music_msg = "No audio files found in music/ folder."

    running = True
    while running:
        clock.tick(FPS)

        # Auto-advance when a track ends naturally
        player.check_end_of_track()

        # --- Event handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                key = event.key

                if key == pygame.K_p:
                    player.play()

                elif key == pygame.K_s:
                    player.stop()

                elif key == pygame.K_n:
                    player.next_track()

                elif key in (pygame.K_b, pygame.K_BACKSPACE):
                    player.previous_track()

                elif key == pygame.K_q or key == pygame.K_ESCAPE:
                    running = False

        # -------------------------------------------------------------------
        # Draw UI
        # -------------------------------------------------------------------
        screen.fill(BG_COLOR)

        # Header panel
        draw_rounded_rect(screen, PANEL_COLOR, (20, 20, WINDOW_WIDTH - 40, 80))
        render_text(screen, font_title, "🎵  MUSIC PLAYER",
                    ACCENT, WINDOW_WIDTH // 2, 38, center=True)

        # Track info panel
        draw_rounded_rect(screen, PANEL_COLOR, (20, 120, WINDOW_WIDTH - 40, 100))

        if player.track_count() == 0:
            render_text(screen, font_track, no_music_msg,
                        MUTED, WINDOW_WIDTH // 2, 155, center=True)
        else:
            # Status badge
            status_color = BUTTON_ACTIVE if player.is_playing else BUTTON_STOP
            render_text(screen, font_small, player.status(),
                        status_color, 40, 130)

            # Track index
            idx_str = f"Track {player.current_index + 1} / {player.track_count()}"
            render_text(screen, font_small, idx_str,
                        MUTED, WINDOW_WIDTH - 40 - 120, 130)

            # Track name (truncated if too long)
            track_name = player.current_track_name()
            if len(track_name) > 42:
                track_name = track_name[:40] + "…"
            render_text(screen, font_track, track_name,
                        TEXT_COLOR, WINDOW_WIDTH // 2, 160, center=True)

        # Controls legend
        draw_rounded_rect(screen, PANEL_COLOR, (20, 240, WINDOW_WIDTH - 40, 130))

        controls = [
            ("[P]", "Play / Resume"),
            ("[S]", "Stop"),
            ("[N]", "Next track"),
            ("[B]", "Previous track"),
            ("[Q]", "Quit"),
        ]

        col_x = [50, 200]
        row_y = 256
        for i, (key_lbl, desc) in enumerate(controls):
            col = i % 2
            row = i // 2
            x = col_x[col] if col < len(col_x) else 370
            y = row_y + row * 28

            # Last item centred
            if i == len(controls) - 1:
                x = WINDOW_WIDTH // 2 - 40

            w = render_text(screen, font_key, key_lbl, ACCENT, x, y)
            render_text(screen, font_small, f"  {desc}", MUTED, x + w, y)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
