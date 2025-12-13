"""
Models package for the Multi-Domain Intelligence Platform.

This package contains all entity classes that represent domain objects:
- User: Represents platform users
- SecurityIncident: Represents cybersecurity incidents
- Dataset: Represents data science datasets
- ITTicket: Represents IT support tickets
"""

from models.user import User
from models.security_incident import SecurityIncident
from models.dataset import Dataset
from models.it_ticket import ITTicket

__all__ = [
    'User',
    'SecurityIncident',
    'Dataset',
    'ITTicket',
]