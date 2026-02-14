import os
from flask import Flask, render_template, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from .api import translate_text
from .history import history_db

def create_app():
    # Explicitly set static_folder to 'static' inside the package
    app = Flask(__name__, 
                template_folder=os.path.join(os.path.dirname(__file__), "templates"),
                static_folder=os.path.join(os.path.dirname(__file__), "static"),
                static_url_path='/static')

    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["200 per day", "50 per hour"],
        storage_uri="memory://",
    )

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/api/translate", methods=["POST"])
    @limiter.limit("5 per minute")
    def api_translate():
        data = request.get_json() or {}
        text = data.get("text", "")
        source = data.get("source", "auto")
        target = data.get("target", "en")
        engine = data.get("engine", "mymemory")
        
        try:
            translated = translate_text(text, source=source, target=target, engine=engine)
            # Save to history
            history_db.add_entry(text, translated, source, target)
            return jsonify({"translatedText": translated})
        except Exception as exc:
            return jsonify({"error": str(exc)}), 500

    @app.route("/api/history", methods=["GET"])
    def get_history():
        recent = history_db.get_recent(limit=10)
        return jsonify(recent)

    return app


def main():
    app = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    app.run(host=host, port=port, debug=True, use_reloader=False)


if __name__ == "__main__":
    main()
