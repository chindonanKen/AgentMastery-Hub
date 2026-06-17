"""
Flask application factory.

Pattern: create_app() keeps the project modular — routes, config,
and extensions are registered in one place.
"""

from flask import Flask

from app.config import Config, TEMPLATES_DIR, STATIC_DIR


def create_app(config_class=Config):
    """Build and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR),
    )
    app.config.from_object(config_class)

    # Register URL blueprints / routes
    from app.routes import register_routes

    register_routes(app)

    return app