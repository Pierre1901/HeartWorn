from game.battle.attack import Attack
from game.battle.effect import Effect

normal_hit = Attack(
    name="Normal Hit",
    damage=15
)

heavy_strike = Attack(
    name="Heavy Strike",
    damage=30,
    accuracy=85
)

death_touch = Attack(
    name="Death Touch",
    damage=0,
    willingness=20,
    effect=Effect.INSTAKILL
)

charm = Attack(
    name="Charm",
    damage=0,
    effect=Effect.CHARM
)