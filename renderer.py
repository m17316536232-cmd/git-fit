from pathlib import Path

import pygame
from settings import (
    BG_COLOR,
    BAR_BG,
    BAR_FILL,
    BAR_BORDER,
    TARGET_COLOR,
    BARBELL_COLOR,
    BAR_W,
    BAR_H,
    BAR_TOP,
    BAR_BOTTOM,
    LEFT_BAR_X,
    RIGHT_BAR_X,
    BARBELL_LEFT_X,
    BARBELL_RIGHT_X,
    HEIGHT_Y,
    TEXT_COLOR,
    WIDTH,
    TOTAL_SETS,
    TOTAL_REPS,
    RISK_COLOR,
    DANGER_COLOR,
    MID_X,
    HUD_MARGIN,
    HUD_LINE,
    MUTED_COLOR,
    PANEL_BG,
    PANEL_SIZE,
    OVERLAY_ALPHA,
    KEY_Y,
    HINT_Y,
    STATE_READY,
    STATE_LIFTING,
    STATE_CHOICE,
    STATE_FAILED,
    STATE_DONE,
    STATE_CHRISTMAS,
    CHRISTMAS_TEXT_X,
    SNOW_COLOR,
    SNOW_RADIUS,
    SNOW_LINE_WIDTH,
)


class Renderer:
    def __init__(self, screen):
        self.screen = screen

        # 1. progress_bar
        self.progress_bar_left = pygame.Rect(LEFT_BAR_X, BAR_TOP, BAR_W, BAR_H)
        self.progress_bar_right = pygame.Rect(RIGHT_BAR_X, BAR_TOP, BAR_W, BAR_H)

        # 2. progress_bar_fill
        self.fill_rect = pygame.Rect(0, 0, BAR_W, 0)
        self.target_rect = pygame.Rect(0, 0, BAR_W, 0)

        # 3. grip
        self.grip_rect = pygame.Rect(0, 0, 22, 18)

        # 4. plates
        self.left_plates = [
            (pygame.Rect(0, 0, 14, 80), 0,   (55, 145, 245)),
            (pygame.Rect(0, 0, 10, 56), -17, (40, 110, 200)),
        ]
        self.right_plates = [
            (pygame.Rect(0, 0, 14, 80), 0,  (55, 145, 245)),
            (pygame.Rect(0, 0, 10, 56), 17, (40, 110, 200)),
        ]

        # fonts
        self.font_small = pygame.font.Font(None, 20)
        self.font_normal = pygame.font.Font(None, 24)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_large = pygame.font.Font(None, 48)
        self.font_title = pygame.font.Font(None, 64)

        # transparent overlay
        self.overlay = pygame.Surface(screen.get_size())
        self.overlay.fill((0, 0, 0))
        self.overlay.set_alpha(OVERLAY_ALPHA)

        image_path = Path(__file__).resolve().parent / "assets" / "christmas_tree.jpg"
        tree = pygame.image.load(image_path).convert()
        height = screen.get_height()
        width = round(height * tree.get_width() / tree.get_height())
        self.tree_image = pygame.transform.smoothscale(tree, (width, height))

    def height_to_y(self, h):
        return BAR_BOTTOM - BAR_H * (h / 100.0)

    def draw(self, game):
        self.screen.fill(BG_COLOR)

        # draw progress bars
        self._draw_progress_bar(self.progress_bar_left, game.left_h, game.cfg)
        self._draw_progress_bar(self.progress_bar_right, game.right_h, game.cfg)

        # draw snowflakes
        self._draw_snow(game)

        # draw barbell
        self._draw_barbell(game.left_h, game.right_h)

        # hud
        self._draw_hud(game)

        # state
        if game.state == STATE_READY:
            self._draw_ready()
        elif game.state == STATE_LIFTING:
            self._draw_hint(game)
        elif game.state == STATE_CHOICE:
            self._draw_choice(game)
        elif game.state == STATE_FAILED:
            self._draw_failure(game)
        elif game.state == STATE_DONE:
            self._draw_results(game)
        elif game.state == STATE_CHRISTMAS:
            self._draw_christmas()

        pygame.display.flip()

    def _draw_progress_bar(self, rect, height, cfg):
        # 1. background
        self.screen.fill(BAR_BG, rect)

        # 2. filling
        fill_h = int(BAR_H * (height / 100.0))
        self.fill_rect.left = rect.left
        self.fill_rect.height = fill_h
        self.fill_rect.bottom = BAR_BOTTOM
        pygame.draw.rect(self.screen, BAR_FILL, self.fill_rect)

        # 3. target
        y_top = int(self.height_to_y(cfg["max_h"]))
        y_bottom = int(self.height_to_y(cfg["min_h"]))
        self.target_rect.left = rect.left
        self.target_rect.top = y_top
        self.target_rect.height = y_bottom - y_top
        self._draw_green_stripes(self.target_rect)

        # 4. border
        pygame.draw.rect(self.screen, BAR_BORDER, rect, width=3)

    def _draw_green_stripes(self, rect,
        spacing=12, width=3):
        original_clip = self.screen.get_clip()
        self.screen.set_clip(rect)

        for x in range(rect.left - rect.height, rect.right, spacing):
            start = (x, rect.bottom)
            end = (x + rect.height, rect.top)
            pygame.draw.line(self.screen, TARGET_COLOR, start, end, width)

        self.screen.set_clip(original_clip)

        pygame.draw.line(self.screen, TARGET_COLOR, (rect.left, rect.top),
            (rect.right, rect.top), 3)
        pygame.draw.line(self.screen, TARGET_COLOR, (rect.left, rect.bottom),
            (rect.right, rect.bottom), 3)

    def _draw_barbell(self, left_h, right_h):
        ly = self.height_to_y(left_h)
        ry = self.height_to_y(right_h)

        # 1. pole
        pygame.draw.line(
            self.screen,
            BARBELL_COLOR,
            (BARBELL_LEFT_X, ly),
            (BARBELL_RIGHT_X, ry),
            width=11,
        )

        # 2. grip
        t_left = 0.25
        t_right = 0.75
        grip_lx = BARBELL_LEFT_X + (BARBELL_RIGHT_X - BARBELL_LEFT_X) * t_left
        grip_ly = ly + (ry - ly) * t_left
        grip_rx = BARBELL_LEFT_X + (BARBELL_RIGHT_X - BARBELL_LEFT_X) * t_right
        grip_ry = ly + (ry - ly) * t_right

        grip_color = (235, 240, 255)
        for gx, gy in ((grip_lx, grip_ly), (grip_rx, grip_ry)):
            self.grip_rect.center = (int(gx), int(gy + 0.25 * self.grip_rect.height))
            pygame.draw.rect(self.screen, grip_color, self.grip_rect)

        # 3. plates
        for plate_rect, offset_x, color in self.left_plates:
            plate_rect.center = (BARBELL_LEFT_X + offset_x, int(ly))
            pygame.draw.rect(self.screen, color, plate_rect)

        for plate_rect, offset_x, color in self.right_plates:
            plate_rect.center = (BARBELL_RIGHT_X + offset_x, int(ry))
            pygame.draw.rect(self.screen, color, plate_rect)











    def _draw_text(self, pos, text, color,align="center",font= None, background=None):
        if not font:
            font = self.font_normal

        text_surface = font.render(str(text), True, color, background)
        text_rect = text_surface.get_rect()

        setattr(text_rect, align, pos)

        self.screen.blit(text_surface, text_rect)

        return text_rect

    def _draw_hud(self, game):
        text = self._draw_text
        medium = self.font_medium
        large = self.font_large
        x = HUD_MARGIN

        # dividing lines
        for y in (55, 580):
            pygame.draw.line(
                self.screen, HUD_LINE,
                (x, y), (WIDTH - x, y), 2
            )

        # title
        text(
            (x, 29), "GIT FIT",
            TARGET_COLOR, "midleft", large
        )

        text(
            (WIDTH - x, 29), "AFZAL ISHRAQ",
            TEXT_COLOR, "midright"
        )

        text(
            (MID_X, 29),
            f"SET {game.current_set}/{TOTAL_SETS}    "
            f"REP {game.current_rep}/{TOTAL_REPS}",
            TEXT_COLOR
        )

        # score
        text(
            (x, 92),
            f"SAVED {game.saved_score}",
            TARGET_COLOR, "midleft", medium
        )

        text(
            (WIDTH - x, 92),
            f"AT RISK {game.risk_score}",
            RISK_COLOR, "midright", medium
        )

        # timer
        timer_color = DANGER_COLOR if game.time_left <= 1 else TEXT_COLOR

        text(
            (MID_X, 88),
            f"{game.time_left:.2f} s",
            timer_color, font=large
        )

        # weight
        text(
            (MID_X, 125),
            f"{game.cfg['weight']} KG",
            MUTED_COLOR
        )

        # heights and keycaps
        for bar, height, key in (
                (self.progress_bar_left, game.left_h, "F"),
                (self.progress_bar_right, game.right_h, "J"),
        ):
            text(
                (bar.centerx, HEIGHT_Y),
                f"{height:.1f}%",
                TEXT_COLOR, font=medium
            )

            keycap = pygame.Rect(0, 0, 48, 42)
            keycap.center = (bar.centerx, KEY_Y)

            pygame.draw.rect(
                self.screen, BAR_BORDER,
                keycap, 2, border_radius=6
            )

            text(
                keycap.center, key,
                TEXT_COLOR, font=medium
            )

    def _draw_ready(self):
        self._draw_text(
            (MID_X, KEY_Y),
            "HOLD F + J TO START",
            TARGET_COLOR,
            font=self.font_medium,
        )

        self._draw_text(
            (MID_X, HINT_Y),
            "Release both keys in the green zones. "
            "Keep the bar level.",
            MUTED_COLOR,
        )

    def _draw_lifting_hint(self, message, color):
        self._draw_text(
            (MID_X, KEY_Y),
            message,
            color,
            font=self.font_medium,
        )

        self._draw_text(
            (MID_X, HINT_Y),
            "F - LEFT ARM       J - RIGHT ARM",
            MUTED_COLOR,
        )

    def _draw_hint(self,game):
        diff = abs(game.left_h - game.right_h)
        if game.can_finish():
            self._draw_lifting_hint("RELEASE NOW!",TARGET_COLOR)
        elif diff > 0.8*game.cfg["max_diff"]:
            self._draw_lifting_hint("BALANCE CRITICAL!",DANGER_COLOR)
        else:
            self._draw_lifting_hint("KEEP LIFTING",TEXT_COLOR)


    def _draw_panel(self, title, color, *, border=True):
        # dark overlay
        self.screen.blit(self.overlay, (0, 0))

        # panel rectangle
        panel = pygame.Rect((0, 0), PANEL_SIZE)
        panel.center = self.screen.get_rect().center

        # Background
        pygame.draw.rect(
            self.screen,
            PANEL_BG,
            panel,
        )

        if border:
            pygame.draw.rect(self.screen, color, panel, 2)

        # Title
        self._draw_text(
            (panel.centerx, panel.top + 48),
            title,
            color,
            font=self.font_large
        )

        return panel

    def _draw_button(self, center, text, color):
        rect = pygame.Rect(0, 0, 260, 56)
        rect.center = center

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            2,
            border_radius=8
        )

        self._draw_text(
            rect.center,
            text,
            color,
            font=self.font_normal
        )

        return rect

    def _draw_choice(self, game):
        panel = self._draw_panel(
            "REP COMPLETE!",
            TARGET_COLOR
        )

        self._draw_text(
            (panel.centerx, panel.top + 105),
            f"+{game.cfg['reward']} GAINS",
            TARGET_COLOR,
            font=self.font_medium
        )

        self._draw_text(
            (panel.centerx, panel.top + 150),
            f"{game.risk_score} POINTS AT RISK",
            RISK_COLOR,
            font=self.font_medium
        )

        self._draw_text(
            (panel.centerx, panel.top + 190),
            "Save your gains or risk another rep?",
            TEXT_COLOR
        )

        self._draw_button(
            (panel.centerx - 150, panel.bottom - 70),
            "[C] COMMIT",
            TARGET_COLOR
        )

        self._draw_button(
            (panel.centerx + 150, panel.bottom - 70),
            "[SPACE] ONE MORE REP",
            RISK_COLOR
        )

    def _draw_failure(self, game):
        panel = self._draw_panel(
            game.fail_reason,
            DANGER_COLOR,
            border=False,
        )

        self._draw_text(
            (panel.centerx, panel.top + 105),
            game.fail_detail,
            TEXT_COLOR
        )

        self._draw_text(
            (panel.centerx, panel.top + 155),
            f"LEFT: {game.left_h:.2f}%     "
            f"RIGHT: {game.right_h:.2f}%",
            MUTED_COLOR
        )

        self._draw_text(
            (panel.centerx, panel.top + 200),
            f"SAVED GAINS: {game.saved_score}",
            TARGET_COLOR,
            font=self.font_medium
        )

        self._draw_button(
            (panel.centerx, panel.bottom - 58),
            "[SPACE] CONTINUE",
            TEXT_COLOR
        )

    def _draw_results(self, game):
        self.screen.fill(BG_COLOR)

        self._draw_text(
            (MID_X, 85),
            "WORKOUT COMPLETE",
            TARGET_COLOR,
            font=self.font_large
        )

        self._draw_text(
            (MID_X, 135),
            "AFZAL ISHRAQ",
            TEXT_COLOR,
            font=self.font_medium
        )

        self._draw_text(
            (MID_X, 215),
            f"{game.saved_score} / 300",
            RISK_COLOR,
            font=self.font_title
        )

        pygame.draw.line(
            self.screen,
            HUD_LINE,
            (200, 265),
            (760, 265),
            2
        )

        for i, record in enumerate(game.history):
            self._draw_text(
                (MID_X, 310 + i * 42),
                record,
                TEXT_COLOR
            )

        pygame.draw.line(
            self.screen,
            HUD_LINE,
            (200, 445),
            (760, 445),
            2
        )

        self._draw_text(
            (MID_X, 495),
            "Ready to push your gains?",
            TEXT_COLOR,
            font=self.font_medium
        )

        self._draw_button(
            (MID_X, 565),
            "[ENTER] GIT PUSH",
            TARGET_COLOR
        )

    def _draw_christmas(self):
        self.screen.fill(BG_COLOR)
        self.screen.blit(self.tree_image, (0, 0))
        text = self._draw_text
        x = CHRISTMAS_TEXT_X
        right = WIDTH - 45

        for y in (94, 548):
            pygame.draw.line(self.screen, HUD_LINE, (x, y), (right, y), 1)

        text((x, 62), "GIT FIT", TARGET_COLOR, "midleft", self.font_medium)
        text((right, 62), "25 DEC 2026", MUTED_COLOR, "midright")
        text((x, 286), "$ git push origin christmas", MUTED_COLOR, "midleft")
        text((x, 339), "Gift delivered!", TARGET_COLOR, "midleft", self.font_large)
        text((x, 586), "[R] PLAY AGAIN", MUTED_COLOR, "midleft")

    def _draw_snowflake(self, x, y):
        x, y = round(x), round(y)
        radius = SNOW_RADIUS

        directions = (
            (0, radius),
            (round(radius * 0.866), round(radius * 0.5)),
            (round(radius * 0.866), -round(radius * 0.5)),
        )

        for dx, dy in directions:
            pygame.draw.line(
                self.screen,
                SNOW_COLOR,
                (x - dx, y - dy),
                (x + dx, y + dy),
                SNOW_LINE_WIDTH
            )

        pygame.draw.circle(
            self.screen,
            TEXT_COLOR,
            (x, y),
            3
        )

    def _draw_snow(self, game):
        for flake in game.snowflakes:
            x = BARBELL_LEFT_X + flake["t"] * (
                    BARBELL_RIGHT_X - BARBELL_LEFT_X
            )

            y = self.height_to_y(flake["h"])

            self._draw_snowflake(x, y)
