from flask import Flask
from .config import Config
from .routes.user_routes import user_bp
from .errors.handlers import register_error_handler

app = Flask(__name__)

app.config.from_object(Config)
app.register_blueprint(user_bp)
register_error_handler(app)

if __name__ == "__main__":
    app.run(debug=True)
