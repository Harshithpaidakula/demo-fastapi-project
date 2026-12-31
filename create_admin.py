from models import User
from database import SessionLocal

from utils import hash_password

db = SessionLocal()

existing_admin = db.query(User).filter(User.role == "Admin").first()

if existing_admin:
    print("Admin Already Exist")
else:
    password = "password"
    new_admin = User(username = "admin",
                     fullname = "Admininstartor",  
                     password_hash = hash_password(password),
                     email = "admin@example.com",
                     role = "Admin"
                    )

    db.add(new_admin)
    db.commit()
    print("admin created successfuly")
db.close()
    






# SessionLocal = sessionmaker(bind=engine)
