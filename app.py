import csv
import io
import json
import os
from flask import Flask, render_template, request
from argus import compare_data

app = Flask(__name__)


def parse_uploaded_csv(file_storage):
    text = file_storage.read().decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text)))


@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    report_json = None
    error = None
    key_col = "id"

    if request.method == "POST":
        old_file = request.files.get("old_file")
        new_file = request.files.get("new_file")
        key_col = request.form.get("key_col", "id").strip() or "id"

        if old_file and new_file:
            try:
                old_rows = parse_uploaded_csv(old_file)
                new_rows = parse_uploaded_csv(new_file)
                report = compare_data(old_rows, new_rows, key=key_col)
                report_json = json.dumps(report, indent=4)
            except Exception as exc:
                error = str(exc)

    return render_template(
        "index.html",
        report=report,
        report_json=report_json,
        error=error,
        key_col=key_col,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
