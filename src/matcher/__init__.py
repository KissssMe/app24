# String matching and scoring module
from .core import weighted_match, simple_match
from .scorer import similarity_score, distance_score

__all__ = ['weighted_match', 'simple_match', 'similarity_score', 'distance_score']

