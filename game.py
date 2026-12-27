import random
import pygame
from settings import (
    REPS,
    TOTAL_SETS,
    TOTAL_REPS,
    STATE_READY,
    STATE_LIFTING,
    STATE_CHOICE,
    STATE_FAILED,
    STATE_DONE,
    FINISH_CUSHION
)


class Game:
    def __init__(self):
        self.reset_match()

    def reset_match(self):
        """reset the whole match"""
        self.saved_score = 0
        self.risk_score = 0
        self.current_set = 1
        self.current_rep = 1
        self.history = []
        self.finish_cushion=0
        self.start_rep()




    def start_next_set(self):
        """another set"""
        self.risk_score = 0
        if self.current_set >= TOTAL_SETS:
            self.state = STATE_DONE
            return
        self.current_set += 1
        self.current_rep = 1
        self.start_rep()

    def start_rep(self):
        """start another rep"""
        self.cfg = REPS[self.current_rep - 1]
        self.left_h = 0.0
        self.right_h = 0.0
        self.time_left = self.cfg["time"]
        self.finish_cushion = 0
        self.fail_reason = ""
        self.fail_detail = ""
        self.snowflakes = []

        # decide which hand is faster randomly
        if random.choice([True, False]):
            self.left_speed = self.cfg["fast"]
            self.right_speed = self.cfg["slow"]
        else:
            self.left_speed = self.cfg["slow"]
            self.right_speed = self.cfg["fast"]

        self.state = STATE_READY

    def handle_keydown(self, key):
        if self.state == STATE_CHOICE:
            if key == pygame.K_c:
                # commit
                self.saved_score += self.risk_score
                self.history.append(f"Set {self.current_set}: SAVED +{self.risk_score}")
                self.start_next_set()
            elif key == pygame.K_SPACE:
                # next rep
                self.current_rep += 1
                self.start_rep()

        elif self.state == STATE_FAILED:
            if key == pygame.K_SPACE:
                self.start_next_set()

        elif self.state == STATE_DONE:
            if key in (pygame.K_r, pygame.K_SPACE):
                self.reset_match()

    def update(self, dt, keys):
        """update game state every frame"""
        holding_f = keys[pygame.K_f]
        holding_j = keys[pygame.K_j]

        # 1. switch condition
        if self.state == STATE_READY:
            if holding_f and holding_j:
                self.state = STATE_LIFTING
            return

        if self.state != STATE_LIFTING:
            return

        # 2. update height
        if holding_f:
            self.left_h += self.left_speed * dt
        if holding_j:
            self.right_h += self.right_speed * dt

        # 3. check time limit
        self.time_left -= dt
        if self.time_left <= 0:
            self.time_left = 0
            self._fail("TIME'S UP", f"Didn't finish within {self.cfg['time']}s.")
            return

        # 4. check high
        max_h = self.cfg["max_h"]
        if self.left_h > max_h or self.right_h > max_h:
            side = "left" if self.left_h > self.right_h else "right"
            peak = max(self.left_h, self.right_h)
            self._fail("TOO HIGH", f"Your {side} side reached {peak:.0f}%. Max is {max_h}%.")
            return

        # 5. check unbalance
        diff = abs(self.left_h - self.right_h)
        if diff > self.cfg["max_diff"]:
            higher = "left" if self.left_h > self.right_h else "right"
            self._fail(
                "BAR UNBALANCED",
                f"Your {higher} side was {diff:.0f} points higher. Max allowed is {self.cfg['max_diff']}.",
            )
            return

        # 6. final check
        if holding_f or holding_j:
            self.finish_cushion = 0
        if not holding_f and not holding_j:
            self.finish_cushion += dt
            self._check_finish()

    def _check_finish(self):
        min_h = self.cfg["min_h"]
        end_diff = self.cfg["end_diff"]
        diff = abs(self.left_h - self.right_h)
        success = self.can_finish()

        if self.finish_cushion >= FINISH_CUSHION:
            if self.left_h < min_h or self.right_h < min_h:
                side = "left" if self.left_h < self.right_h else "right"
                low = min(self.left_h, self.right_h)
                self._fail("TOO LOW", f"Your {side} side reached only {low:.0f}%. Min is {min_h}%.")
                return

            if diff > end_diff:
                self._fail(
                    "UNEVEN FINISH",
                    f"Final difference was {diff:.0f}. Max allowed is {end_diff}.",
                )
                return

        # success
        if success:
            self.risk_score += self.cfg["reward"]
            if self.current_rep >= TOTAL_REPS:
                # Rep 5 完成自动保存
                self.saved_score += self.risk_score
                self.history.append(f"Set {self.current_set}: CLEAR +{self.risk_score}")
                self.start_next_set()
            else:
                self.state = STATE_CHOICE

    def can_finish(self):
        min_h = self.cfg["min_h"]
        end_diff = self.cfg["end_diff"]
        diff = abs(self.left_h - self.right_h)
        return not((self.left_h < min_h or self.right_h < min_h) or (diff > end_diff))

    def _fail(self, reason, detail):
        self.fail_reason = reason
        self.fail_detail = detail
        self.history.append(f"Set {self.current_set}: FAILED ({reason}, -{self.risk_score})")
        self.risk_score = 0
        self.state = STATE_FAILED