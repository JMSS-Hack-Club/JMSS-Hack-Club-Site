from flask import Flask, jsonify, render_template

from helpers.paths import resource_path


def create_app():
    app = Flask(
        "JMSSHC",
        template_folder=resource_path("templates"),
        static_folder=resource_path("static")
    )

    @app.route("/")
    def main_page():
        return render_template("index.html")

    return app