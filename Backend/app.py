from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

from app.auth.routes import auth_bp
from app.tasks.routes import tasks_bp
from app.models import db  # fixed import for db

app = Flask(__name__)
CORS(app)

# Configurations
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(tasks_bp, url_prefix='/task')

if __name__ == '__main__':
    app.run(debug=True)
