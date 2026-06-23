"""Entidades de dominio del juego.

`ActivePower` es puro y se importa directamente. Las entidades graficas
(`Player`, `Enemy`, `Projectile`) tocan Pygame en sus metodos `draw`, por lo
que se cargan de forma perezosa (PEP 562) para no exigir Pygame a quien solo
use el modelo de poderes.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .powers import ActivePower

if TYPE_CHECKING:
    from .entities import Color, Enemy, Player, Projectile

__all__ = ["ActivePower", "Color", "Enemy", "Player", "Projectile"]

_LAZY = {"Color", "Enemy", "Player", "Projectile"}


def __getattr__(name: str) -> object:
    if name in _LAZY:
        from . import entities

        return getattr(entities, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
