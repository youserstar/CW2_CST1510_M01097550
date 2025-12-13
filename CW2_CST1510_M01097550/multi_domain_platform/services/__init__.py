"""
Services package for the Multi-Domain Intelligence Platform.

This package contains service classes that coordinate operations:
- DatabaseManager: Handles all database connections and queries
- AuthManager: Handles user authentication and registration
- AIAssistant: Wraps AI/LLM API calls
"""

from services.database_manager import DatabaseManager
from services.auth_manager import AuthManager, SimpleHasher
from services.ai_assistant import AIAssistant

__all__ = [
    'DatabaseManager',
    'AuthManager',
    'SimpleHasher',
    'AIAssistant',
]