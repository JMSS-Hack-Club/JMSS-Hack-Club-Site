import os
import sys
from pathlib import Path


def resource_path(relatve_path:str) -> str:
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS #type: ignore
    else:
        base_path = (
            Path(__file__).resolve().parent.parent
        )
    return os.path.join(base_path, relatve_path)