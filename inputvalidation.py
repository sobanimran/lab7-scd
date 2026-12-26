from flask import Flask, render_template_string, request
import re

app = Flask(__name__)

FORM = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>2nd Semester University Feedback Survey</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 700px; margin: 30px auto; }
        label { display: block; margin-top: 12px; font-weight: bold; }
        input, textarea, select { width: 100%; padding: 8px; margin-top: 5px; }
        button { margin-top: 16px; padding: 10px 18px; }
        .error { color: darkred; }
        .success { color: green; }
    </style>
</head>
<body>
    <h1>2nd Semester University Feedback Survey</h1>
    {% if success %}<p class="success">{{ success }}</p>{% endif %}
    {% if errors %}<ul class="error">{% for error in errors %}<li>{{ error }}</li>{% endfor %}</ul>{% endif %}
    <form method="post">
        <label for="userid">User ID *</label>
        <input id="userid" name="userid" value="{{ values.userid or '' }}" required>

        <label for="name">Student Name *</label>
        <input id="name" name="name" value="{{ values.name or '' }}" required>

        <label for="email">Email *</label>
        <input id="email" name="email" type="email" value="{{ values.email or '' }}" required>

        <label for="rating">Overall university experience *</label>
        <select id="rating" name="rating" required>
            <option value="">Select rating</option>
            {% for number in range(1, 6) %}
            <option value="{{ number }}" {% if values.rating == number|string %}selected{% endif %}>{{ number }} - {% if number == 1 %}Very poor{% elif number == 5 %}Excellent{% else %}{{ ['','Poor','Fair','Good','Very good'][number] }}{% endif %}</option>
            {% endfor %}
        </select>

        <label for="feedback">Feedback for the 2nd semester *</label>
        <textarea id="feedback" name="feedback" rows="6" required>{{ values.feedback or '' }}</textarea>

        <button type="submit">Submit Feedback</button>
    </form>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def survey():
    values = {key: request.form.get(key, "") for key in
              ("userid", "name", "email", "rating", "feedback")}
    errors = []
    success = None

    if request.method == "POST":
        userid = values["userid"].strip()
        name = values["name"].strip()
        email = values["email"].strip()
        feedback = values["feedback"].strip()

        if not userid:
            errors.append("User ID is required.")
        elif not re.fullmatch(r"[A-Za-z0-9_-]{3,20}", userid):
            errors.append("User ID must be 3-20 characters and contain only letters, numbers, _ or -." )

        if not name:
            errors.append("Name is required.")
        elif len(name) < 2:
            errors.append("Name must contain at least 2 characters.")

        if not email:
            errors.append("Email is required.")
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            errors.append("Enter a valid email address.")

        if values["rating"] not in {"1", "2", "3", "4", "5"}:
            errors.append("Please select a rating from 1 to 5.")

        if not feedback:
            errors.append("Feedback is required.")
        elif len(feedback) < 10:
            errors.append("Feedback must contain at least 10 characters.")

        if not errors:
            success = "Thank you! Your feedback has been submitted."
            values = {key: "" for key in values}

    return render_template_string(FORM, errors=errors, success=success, values=values)


if __name__ == "__main__":
    app.run(debug=True)
