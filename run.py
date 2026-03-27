from app import create_app, db
from app.model.driver import DriverRepo
import os

app = create_app()

def init_db():
    with app.app_context():
        os.makedirs('instance', exist_ok=True)
        db.create_all()
        repo = DriverRepo()
        if not repo.get_by_username('admin'):
            admin_driver = repo.add('admin', 'adminpass', 'admin')
            admin_driver.name = 'Администратор'
            admin_driver.car_model = 'System'
            admin_driver.car_number = 'ADMIN'
            db.session.commit()

if __name__ == "__main__":
    init_db()
    app.run(debug=True, host='0.0.0.0')
