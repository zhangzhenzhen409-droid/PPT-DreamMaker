"""Simple Flask web UI for PPT DreamMaker."""

from __future__ import annotations

import json
import tempfile
import os

from flask import Flask, render_template, request, send_file, jsonify
from flask_cors import CORS


def create_app():
    app = Flask(__name__,
                template_folder=os.path.join(os.path.dirname(__file__), "templates"),
                static_folder=os.path.join(os.path.dirname(__file__), "static"))
    CORS(app)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/api/themes")
    def api_themes():
        from ppt_dreammaker.themes import memphis, handdrawn, apple_keynote  # noqa: F401
        from ppt_dreammaker.themes.registry import list_themes
        return jsonify(list_themes())

    @app.route("/api/templates")
    def api_templates():
        from ppt_dreammaker.content.templates import get_templates
        return jsonify([{"name": n, "description": d} for n, d in get_templates()])

    @app.route("/api/templates/<name>")
    def api_template_content(name):
        from ppt_dreammaker.content.templates import get_template_content
        content = get_template_content(name)
        if content is None:
            return jsonify({"error": "Template not found"}), 404
        return jsonify({"content": content})

    @app.route("/api/samples")
    def api_samples():
        samples_dir = os.path.join(os.path.dirname(__file__), "static", "samples")
        if not os.path.isdir(samples_dir):
            return jsonify([])
        samples = []
        for f in sorted(os.listdir(samples_dir)):
            if f.endswith(".pptx"):
                theme = f.replace("_sample.pptx", "")
                samples.append({"name": theme, "filename": f, "url": f"/static/samples/{f}"})
        return jsonify(samples)

    @app.route("/api/samples/<filename>")
    def api_download_sample(filename):
        samples_dir = os.path.join(os.path.dirname(__file__), "static", "samples")
        filepath = os.path.join(samples_dir, filename)
        if not os.path.isfile(filepath) or not filename.endswith(".pptx"):
            return jsonify({"error": "Sample not found"}), 404
        return send_file(filepath, as_attachment=True, download_name=filename)

    @app.route("/api/generate", methods=["POST"])
    def api_generate():
        data = request.json or {}
        outline_text = data.get("outline", "")
        theme = data.get("theme", "memphis")
        author = data.get("author", "")
        title = data.get("title", "")

        if not outline_text.strip():
            return jsonify({"error": "Outline is required"}), 400

        try:
            from ppt_dreammaker.content.parser import parse_outline
            from ppt_dreammaker.core.engine import generate

            # Write outline to temp file for parser
            with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
                f.write(outline_text)
                tmp_path = f.name

            try:
                parsed = parse_outline(tmp_path)
            finally:
                os.unlink(tmp_path)

            if title:
                parsed.config.title = title
            if author:
                parsed.config.author = author
            parsed.config.theme = theme

            with tempfile.NamedTemporaryFile(suffix=".pptx", delete=False) as f:
                output_path = f.name

            pptx_path, notes_path = generate(parsed, output_path)
            return send_file(pptx_path, as_attachment=True,
                             download_name=f"{parsed.config.title or 'presentation'}.pptx")
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
