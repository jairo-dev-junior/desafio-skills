from flask import Flask

from config.settings import load_settings
from database import close_db, init_db
from middlewares.error_handler import register_error_handlers
from views.routes import api


def create_app(settings=None) -> Flask:
    app = Flask(__name__)
    active_settings = settings or load_settings()
    app.config.from_mapping(active_settings.to_flask_config())

    app.teardown_appcontext(close_db)
    app.register_blueprint(api)
    register_error_handlers(app)
    init_db(app)

    return app


if __name__ == "__main__":
    create_app().run()
