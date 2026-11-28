from flask import Flask, render_template, request, send_file
from engine import run_inference
from db import save_case, get_case
from report_generator import generate_pdf_report

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/questionnaire")
def questionnaire():
    category = request.args.get("category", "defective_products")
    return render_template("questionnaire.html", category=category)


@app.route("/assess", methods=["POST"])
def assess():
    user_name = request.form.get("user_name", "Consumer")
    category = request.form.get("category", "defective_products")

    user_facts = {}
    for key, value in request.form.items():
        if key not in ("user_name", "category"):
            user_facts[key] = value

    result = run_inference(user_facts)
    case_id = save_case(user_name, category, user_facts, result["triggered_rules"])

    return render_template(
        "result.html",
        user_name=user_name,
        result=result,
        case_id=case_id
    )


@app.route("/reference")
def reference():
    return render_template("reference.html")


@app.route("/download_report/<int:case_id>")
def download_report(case_id):
    case_data = get_case(case_id)
    if case_data is None:
        return "Case not found.", 404

    pdf_buffer = generate_pdf_report(case_data)
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"LegalAid_Case_{case_id}.pdf",
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)