from flask import Flask
import os
import logging
from config.settings import Config

def create_app():
    app = Flask(__name__, static_folder='../static', template_folder='../templates')
    app.config.from_object(Config)

    # Setup basic logging
    os.makedirs('logs', exist_ok=True)
    logging.basicConfig(filename='logs/app.log', level=logging.INFO, 
                        format='%(asctime)s %(levelname)s: %(message)s')

    # Ensure upload directories exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

    with app.app_context():
        # Import routes and register blueprint
        from app.routes import main_bp
        app.register_blueprint(main_bp)

    return app
