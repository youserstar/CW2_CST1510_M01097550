from typing import Optional
from models.user import User
from services.database_manager import DatabaseManager
import bcrypt

class SimpleHasher:

    def hash_password(plain: str) -> str:
        return bcrypt.sha256(plain.encode("utf-8")).hexdigest()

    def check_password(plain: str, hashed: str) -> bool:
        return SimpleHasher.hash_password(plain) == hashed
    
class AuthManager:

    def __init__(self, db: DatabaseManager):
        self._db = db
    def register_user(self, username: str, password: str, role: str = "user"):
        password_hash = SimpleHasher.hash_password(password)
        self._db.execute_query(
            (username, password_hash, role),
        )

    def login_user(self, username: str, password: str) -> Optional[User]:
        row = self._db.fetch_one(
            (username,),(password)
        )
 
        if row is None:
            return None
    
        username_db, password_hash_db, role_db = row
        if SimpleHasher.check_password(password, password_hash_db):
            return User(username_db, password_hash_db, role_db)
    
        return None