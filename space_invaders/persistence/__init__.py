"""Persistencia local (ranking de mejor puntuacion)."""

from .storage import load_best_score, save_best_score

__all__ = ["load_best_score", "save_best_score"]
