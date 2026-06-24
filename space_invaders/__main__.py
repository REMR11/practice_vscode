"""Permite ejecutar el juego con `python -m space_invaders`."""

from __future__ import annotations

import sys
import traceback

import pygame

from . import GameManager


def main() -> int:
    """Ejecuta la aplicacion y devuelve codigo de salida."""

    try:
        game = GameManager()
        game.run()
        return 0
    except pygame.error as error:
        print(f"Error de Pygame: {error}", file=sys.stderr)
    except Exception as error:  # noqa: BLE001
        print(f"Error inesperado: {error}", file=sys.stderr)
        traceback.print_exc()
    finally:
        pygame.quit()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
