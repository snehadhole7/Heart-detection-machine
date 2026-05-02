"""
Heart Detection System - Main Package
"""
__version__ = "1.0.0"
__author__ = "Vaibhav Dhole"

from src.config.config import Config
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

__all__ = ['Config', 'setup_logger', 'logger']
