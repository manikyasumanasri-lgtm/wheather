from backend.app.database import SessionLocal
from backend.app.models import User
from backend.app.auth import get_password_hash
db = SessionLocal()
u = User(username='test', password_hash=get_password_hash('test'))
db.add(u)
db.commit()
print('Success!')
