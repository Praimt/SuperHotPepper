from flask import Flask
from flask_migrate import Migrate

from config import Config
from models import db
from routes.main import bp as main_bp
from services.seed import seed_if_empty


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    Migrate(app, db)
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()
        seed_if_empty()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(port=5055)
