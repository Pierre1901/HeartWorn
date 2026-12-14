class Spirit:
    def __init__(self, name, hp, preferences, sins, attacks):
        self.name = name
        self.sins = sins
        self.max_hp = hp
        self.hp = hp
        self.affection = 0
        self.preferences = preferences
        self.attacks = attacks
        self.is_wild = False

    def interact(self, card):
        value = self.preferences.get(card.type, 0)

        self.affection = max(
            0,
            min(100, self.affection + value)
        )

        return value

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)

    def is_alive(self):
        return self.hp > 0

    def set_hp(self, hp):
        self.hp = hp

    def heal(self, nb_heal):
        if self.hp > 0:
            self.hp = min(self.hp + nb_heal, self.max_hp)