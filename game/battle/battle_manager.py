import random
from game.battle.effect import Effect


class BattleManager:
    def __init__(self, player_spirit, enemy_spirit):
        self.player_spirit = player_spirit
        self.enemy_spirit = enemy_spirit
        self.battle_over = False
        self.winner = None

    def player_attack(self, attack):
        if self.battle_over:
            return
        damage = attack.damage
        if attack.effect == Effect.INSTAKILL:
            self.enemy_spirit.set_hp(0)
            return
        self.enemy_spirit.take_damage(damage)
        if not self.enemy_spirit.is_alive():
            self.battle_over = True
            self.winner = self.player_spirit.name
            return
        self.enemy_turn()

    def enemy_turn(self):
        if self.battle_over:
            return
        attack = random.choice(self.enemy_spirit.attacks)
        damage = attack.damage

        self.player_spirit.take_damage(damage)

        if not self.player_spirit.is_alive():
            self.battle_over = True
            self.winner = self.enemy_spirit.name
            return

