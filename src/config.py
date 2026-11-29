"""This module specifies configurations for the game"""
from pathlib import Path

WHITE = ( 255, 255, 255)
BLACK = ( 0, 0, 0)
SECOND = 1000

FONT = None

# pylint:disable-next=invalid-name
screen = None

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RES_DIR = PROJECT_ROOT / "res"


def resource_path(*parts):
    """Return an absolute, platform-native path below the res directory."""
    return str(RES_DIR.joinpath(*parts))


ICONPATH = resource_path("icons", "icon.png")
