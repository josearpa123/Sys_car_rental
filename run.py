import time
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from app import create_app, db

app = create_app()


def wait_for_db():
    with app.app_context():
        for attempt in range(30):
            try:
                with db.engine.connect() as conn:
                    conn.execute(text('SELECT 1'))
                print("Base de datos lista.")
                return
            except OperationalError:
                print(f"Esperando base de datos... intento {attempt + 1}/30")
                time.sleep(2)
        raise RuntimeError("No se pudo conectar a la base de datos.")


if __name__ == '__main__':
    wait_for_db()
    with app.app_context():
        db.create_all()
        from app.seed import seed_data
        seed_data()
    app.run(host='0.0.0.0', port=5000, debug=False)
