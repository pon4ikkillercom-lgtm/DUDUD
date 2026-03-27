# init_db.py
import os
import sys

# Добавляем корень проекта в путь, чтобы импорты работали корректно
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.model.driver import DriverRepo

def init_database():
    app = create_app()
    with app.app_context():
        # Создаем папку instance, если её нет
        os.makedirs('instance', exist_ok=True)

        try:
            db.create_all()
            print("✅ Таблицы базы данных созданы")

            repo = DriverRepo()
            if not repo.get_by_username('admin'):
                admin = repo.add('admin', 'adminpass', 'admin')
                admin.name = 'Администратор'
                admin.car_model = 'System'
                admin.car_number = 'ADMIN'
                db.session.commit()
                print("✅ Администратор создан")
            else:
                print("ℹ️ Администратор уже существует")

        except Exception as e:
            print(f"❌ Ошибка инициализации: {e}")
            raise

if __name__ == "__main__":
    init_database()
