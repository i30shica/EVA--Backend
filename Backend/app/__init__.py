from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db = SQLAlchemy()  # 👈 only one global instance

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///eva.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)         # 👈 IMPORTANT: bind db to app
    CORS(app)

    # import and register blueprints
    from app.tasks.routes import task_bp
    from app.auth.routes import auth_bp

    app.register_blueprint(task_bp, url_prefix="/task")
    app.register_blueprint(auth_bp, url_prefix="/auth")

    return app
