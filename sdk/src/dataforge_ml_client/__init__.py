"""Lightweight client for DataForge ML's educational inference API."""
from .client import DataForgeClient, DataForgeError

__version__ = "0.3.0"
__all__ = ["DataForgeClient", "DataForgeError"]
