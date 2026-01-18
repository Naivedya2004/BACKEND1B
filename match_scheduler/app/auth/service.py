from app.models.user import User
from app.utils.security import hash_password, verify_password
from app.utils.jwt import create_access_token

def register_user(db, email, password):
    hashed = hash_password(password)
    user = User(email=email, password_hash=hashed)
    db.add(user)
    db.commit()
    return user

def login_user(db, email, password):
    user = db.query(User).filter_by(email=email).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    token = create_access_token({"user_id": user.id})
    return token
