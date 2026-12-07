"""
Evolution Engine for the Cyber AI platform.

Implements a controlled evolutionary loop:
- Generate strategies
- Test in lab/simulation
- Score with fitness function
- Select successful variants
- Archive elite strategies
- Learn from failures
"""

from .archive import EliteArchive
from .engine import EvolutionEngine
from .evaluation import EvaluationEngine
from .fitness import FitnessFunction
from .mutation import MutationEngine
from .population import Population
from .selection import SelectionEngine
from .strategy import Strategy, StrategyStatus
from .wargame import GhostWargame

__all__ = [
    "EliteArchive",
    "EvaluationEngine",
    "EvolutionEngine",
    "FitnessFunction",
    "GhostWargame",
    "MutationEngine",
    "Population",
    "SelectionEngine",
    "Strategy",
    "StrategyStatus",
]
