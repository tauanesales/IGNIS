from typing import Callable, Optional

from src.algorithms.ignis.algorithm import ignis_runner

options: dict[str, Callable[[Optional[dict]], None]] = {
    "ignis": ignis_runner,
}
