
import pygame

from game.battle.battle_manager import BattleManager
from game.battle.spirits import Spirit
from game.battle.sin import Sin
from game.battle.attack_name import *


class BattleScene:

    def __init__(self, screen):

        self.screen = screen

        self.width = screen.get_width()
        self.height = screen.get_height()

        self.background = (30, 30, 45)
        self.white = (255, 255, 255)
        self.green = (65, 190, 100)
        self.red = (210, 65, 65)
        self.purple = (150, 100, 210)

        self.font = pygame.font.Font(None, 32)
        self.big_font = pygame.font.Font(None, 64)
        self.small_font = pygame.font.Font(None, 24)

        self.player_spirit = Spirit(
            name="Luna",
            hp=100,
            preferences={},
            sins=Sin.LUST,
            attacks=[normal_hit, heavy_strike, death_touch]
        )

        self.enemy_spirit = Spirit(
            name="Wrathling",
            hp=100,
            preferences={},
            sins=Sin.WRATH,
            attacks=[normal_hit, heavy_strike]
        )
        # self.enemy_spirit.take_damage(75)

        self.battle_manager = BattleManager(
            self.player_spirit,
            self.enemy_spirit
        )
        self.attack_button = pygame.Rect(500, 600, 200, 60)
        self.show_attack_menu = False

        self.attack_buttons = []

        for i, attack in enumerate(self.player_spirit.attacks):
            button = pygame.Rect(400, 450 + i * 55, 250, 45)
            self.attack_buttons.append((button, attack))

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.attack_button.collidepoint(event.pos):
                self.show_attack_menu = True

            elif self.show_attack_menu:

                for button, attack in self.attack_buttons:
                    if button.collidepoint(event.pos):
                        self.battle_manager.player_attack(attack)
                        self.show_attack_menu = False
                        break

    def update(self, dt):
        pass

    def draw_text(self, text, font, color, x, y):

        surface = font.render(text, True, color)
        self.screen.blit(surface, (x, y))

    def draw_hp_bar(self, x, y, width, height, hp, max_hp):

        ratio = hp / max_hp

        pygame.draw.rect(
            self.screen,
            (15, 15, 20),
            (x, y, width, height)
        )

        color = self.green if ratio > 0.5 else self.red

        pygame.draw.rect(
            self.screen,
            color,
            (x, y, width * ratio, height)
        )

    def draw_spirit(self, spirit, x, y):

        color = self.purple if spirit.sins == Sin.LUST else self.red

        pygame.draw.circle(
            self.screen,
            color,
            (x, y),
            65
        )

        self.draw_text(
            spirit.name,
            self.font,
            self.white,
            x - 55,
            y + 80
        )

        self.draw_text(
            spirit.sins.name,
            self.small_font,
            color,
            x - 55,
            y + 110
        )

        self.draw_hp_bar(
            x - 70,
            y + 140,
            140,
            15,
            spirit.hp,
            spirit.max_hp
        )


    def draw(self):

        self.screen.fill(self.background)

        pygame.draw.rect(
            self.screen,
            (45, 55, 50),
            (0, 420, self.width, 280)
        )

        pygame.draw.ellipse(
            self.screen,
            (75, 85, 75),
            (570, 240, 300, 75)
        )

        pygame.draw.ellipse(
            self.screen,
            (75, 85, 75),
            (100, 470, 300, 75)
        )

        self.draw_spirit(self.enemy_spirit, 720, 180)
        self.draw_spirit(self.player_spirit, 250, 410)

        self.draw_text(
            "BATTLE",
            self.big_font,
            self.white,
            25,
            20
        )
        if not self.show_attack_menu:

            pygame.draw.rect(self.screen, self.red, self.attack_button)

            text = self.font.render("ATTACK", True, self.white)
            text_rect = text.get_rect(center=self.attack_button.center)

            self.screen.blit(text, text_rect)

        else:

            for button, attack in self.attack_buttons:
                pygame.draw.rect(self.screen, (70, 55, 90), button)

                text = self.font.render(attack.name, True, self.white)
                text_rect = text.get_rect(center=button.center)

                self.screen.blit(text, text_rect)
