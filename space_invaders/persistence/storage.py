"""Persistencia simple del ranking local."""

from __future__ import annotations

from pathlib import Path

# El archivo de ranking vive en la raiz del proyecto (dos niveles por encima
# de este modulo: space_invaders/persistence/storage.py -> raiz).
DEFAULT_RANKING_FILE = Path(__file__).resolve().parents[2] / "highscore.txt"


def load_best_score(file_path: Path = DEFAULT_RANKING_FILE) -> int:
    """Carga la mejor puntuacion almacenada.

    Si el archivo no existe o el contenido es invalido, retorna 0.
    """

    try:
        content = file_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return 0
    except OSError:
        return 0

    if not content:
        return 0

    try:
        parsed_score = int(content)
    except ValueError:
        return 0

    return max(0, parsed_score)


def save_best_score(score: int, file_path: Path = DEFAULT_RANKING_FILE) -> bool:
    """Guarda la mejor puntuacion.

    Devuelve True si se pudo persistir correctamente.
    """

    if score < 0:
        raise ValueError("La puntuacion no puede ser negativa.")

    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(str(score), encoding="utf-8")
    except OSError:
        return False
    return True
