from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib import styles


from flask import Flask, render_template, request, jsonify
from backend.tools.ai_service import (
    analyze_resume,
    match_resume,
    generate_cover_letter,
    ats_checker
)


app = Flask(
    __name__,
    template_folder="frontend/templates"
)

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route(
    "/analyze",
    methods=["POST"]
)
def analyze():

    data = request.json

    resume = data["resume"]

    result = analyze_resume(
        resume
    )

    return jsonify({
        "reply":result
    })

@app.route(
"/match",
methods=["POST"]
)
def match():

    data=request.json

    resume=data["resume"]

    job=data["job"]

    result=match_resume(
        resume,
        job
    )

    return jsonify({
        "reply":result
    })


@app.route(
"/cover",
methods=["POST"]
)
def cover():

    data=request.json

    resume=data["resume"]

    job=data["job"]

    result=generate_cover_letter(
        resume,
        job
    )

    return jsonify({
        "reply":result
    })
@app.route(
"/download",
methods=["POST"]
)
def download():

    data=request.json

    text=data["text"]

    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib import styles

    doc=SimpleDocTemplate(
        "cover_letter.pdf"
    )

    styleSheet=styles.getSampleStyleSheet()

    story=[]

    lines=text.split("\n")

    for line in lines:

        if line.strip():

            story.append(
                Paragraph(
                    line,
                    styleSheet["BodyText"]
                )
            )

            story.append(
                Spacer(
                    1,
                    10
                )
            )

    doc.build(story)

    return send_file(
        "cover_letter.pdf",
        as_attachment=True
    )

@app.route(
"/ats",
methods=["POST"]
)
def ats():

    data=request.json

    resume=data["resume"]

    job=data["job"]

    result=ats_checker(
        resume,
        job
    )

    return jsonify({
        "reply":result
    })

if __name__=="__main__":
    app.run(
        debug=True
    )