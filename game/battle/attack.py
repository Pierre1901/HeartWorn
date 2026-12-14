class Attack:
    def __init__(
            self,
            name,
            damage,
            accuracy=100,
            willingness=100,
            effect=None
    ):
        self.name = name
        self.damage = damage
        self.accuracy = accuracy
        self.willingness = willingness
        self.effect = effect