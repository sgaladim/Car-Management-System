"""
Flask application factory and initialization.
"""
from flask import Flask, redirect
import os

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DATABASE'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), '8_CarManagementSystem.db')
    
    # Initialize database connection
    from app.db import init_db
    init_db(app)
    
    # Register blueprints
    from app.routes_cars import cars_bp
    from app.routes_manufacturers import manufacturers_bp
    
    app.register_blueprint(cars_bp, url_prefix='/cars')
    app.register_blueprint(manufacturers_bp, url_prefix='/manufacturers')
    
    # Home route
    @app.route('/')
    def index():
        return redirect('/cars')
    
    # Context processor for current year
    @app.context_processor
    def inject_current_year():
        from datetime import datetime
        return {'current_year': datetime.now().year}
    
    # Security headers
    @app.after_request
    def set_security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        return response
    
    return app

