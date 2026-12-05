from flask import Flask, jsonify, render_template, request

from .api import bp as api_bp
from .app import bp as app_bp
from .auth import bp as auth_bp

BLUEPRINTS = (
    (api_bp, "/api"),
    (app_bp, "/"),
    (auth_bp, "/auth"),
)


def _register_blueprints(app: Flask) -> None:
    for blueprint, prefix in BLUEPRINTS:
        app.register_blueprint(blueprint, url_prefix=prefix)


def _register_utility_routes(app: Flask) -> None:
    @app.route("/health")
    def health():
        """health-check ep"""
        return jsonify({"status": "ok"})

    @app.errorhandler(404)
    def not_found(e):
        page = request.url.split("/")[-1]
        if len(page) >= 15:
            page = page[:10] + "..."
        return render_template(["404.html.j2","404.html"]), 404


def register_routes(app: Flask) -> None:
    _register_blueprints(app)
    _register_utility_routes(app)
