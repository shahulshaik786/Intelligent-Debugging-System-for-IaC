from flask import Flask, render_template, request
import subprocess
import os
import tempfile

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    output = ""
    if request.method == "POST":
        user_input = request.form.get("code", "").strip()
        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename != "":
            # Save the uploaded file temporarily
            temp_dir = tempfile.mkdtemp()
            file_path = os.path.join(temp_dir, uploaded_file.filename)
            uploaded_file.save(file_path)

            # Run debugger on uploaded file
            result = subprocess.run(
                ["python3", "iac_debugger_extended.py", file_path],
                text=True,
                capture_output=True
            )
            output = result.stdout if result.stdout else result.stderr

        elif user_input:
            # Save pasted code temporarily to a .tf file
            temp_dir = tempfile.mkdtemp()
            file_path = os.path.join(temp_dir, "pasted_input.tf")
            with open(file_path, "w") as f:
                f.write(user_input)

            result = subprocess.run(
                ["python3", "iac_debugger_extended.py", file_path],
                text=True,
                capture_output=True
            )
            output = result.stdout if result.stdout else result.stderr

        else:
            output = "No input provided. Please paste code or upload a file."

    return render_template("index.html", output=output)

if __name__ == "__main__":
    app.run(debug=True)
