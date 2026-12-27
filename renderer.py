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
    LEFT_HEIGHT_X,
    RIGHT_HEIGHT_X,
    HEIGHT_Y, TEXT_COLOR,
    WIDTH,
    HEIGHT,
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

        # initialize font
        self.font_normal = pygame.font.Font(None, 24)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_large = pygame.font.Font(None, 48)

    def height_to_y(self, h):
        return BAR_BOTTOM - BAR_H * (h / 100.0)

    def draw(self, game):
        self.screen.fill(BG_COLOR)

        # draw progress bars
        self._draw_progress_bar(self.progress_bar_left, game.left_h, game.cfg)
        self._draw_progress_bar(self.progress_bar_right, game.right_h, game.cfg)

        # draw barbell
        self._draw_barbell(game.left_h, game.right_h)

        # draw text
        self._draw_text((LEFT_HEIGHT_X, HEIGHT_Y), int(game.left_h),
            TEXT_COLOR, font=self.font_medium)
        self._draw_text((RIGHT_HEIGHT_X, HEIGHT_Y), int(game.right_h),
            TEXT_COLOR, font=self.font_medium)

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
