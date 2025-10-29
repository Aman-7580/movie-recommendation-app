from app import app, db
from models import Admin
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

with app.app_context():

    Admin.query.delete()
    db.session.commit()

    hashed_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
    admin = Admin(username='admin', password=hashed_pw)
    db.session.add(admin)
    db.session.commit()
    print("✅ Admin created successfully with username=admin and password=admin123")
