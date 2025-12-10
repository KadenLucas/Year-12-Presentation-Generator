from flask import render_template, request, send_file
from generator.presentation import generate
from generator import app


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html")
    
    elif request.method == "POST":
        presentation = generate(
            "assets/template.pptx",
            request.form.get("year"),
            request.files.get("activities").stream,
            request.files.get("awards").stream,
            request.files.getlist("year-7-photos"),
            request.files.getlist("year-12-photos")
        )
        
        presentation.seek(0)
        return send_file(
            presentation,
            "application/vnd.openxmlformats-officedocument.presentationml.presentation",
            True,
            "presentation.pptx",
            False,
            False
        )