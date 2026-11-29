import os
from dotenv import load_dotenv
from flask import Flask, render_template_string, request
from google import genai
load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL_NAME = os.environ.get("MODEL_NAME", "gemini-3.5-flash")

app = Flask(__name__)

PANTRY_ITEMS = "haldi, chilli powder, tomato ketchup, water, garam masala, oil"


def generate_recipe(components):
    prompt = (
        "You are a helpful cooking assistant. "
        "Suggest a recipe using the items listed as available. "
        "Give the recipe a nice name on the first line. "
        "Then share the recipe step by step. "
        "At the end, write a fun fact about the recipe or any ingredient used. "
        f"Available items: {components}, {PANTRY_ITEMS}"
    )
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text


HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Infinite Recipe Generator</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <script>
    async function generateRecipe() {
      const output = document.querySelector('#output');
      output.textContent = 'Cooking a recipe for you...';
      const response = await fetch('/generate', {
        method: 'POST',
        body: new FormData(document.querySelector('#recipe-form'))
      });
      output.textContent = await response.text();
    }

    function copyToClipboard() {
      const text = document.querySelector('#output').textContent;
      navigator.clipboard.writeText(text).then(() => alert('Copied to clipboard'));
    }
  </script>
</head>
<body>
  <div class="container">
    <h1 class="my-4">Custom Recipe Generator</h1>
    <form id="recipe-form" onsubmit="event.preventDefault(); generateRecipe();" class="mb-3">
      <div class="mb-3">
        <label for="components" class="form-label">Ingredients/Items:</label>
        <input type="text" class="form-control" id="components" name="components"
               placeholder="e.g. bread, jam, paneer" required>
      </div>
      <button type="submit" class="btn btn-primary">Share a recipe with me</button>
    </form>

    <div class="card">
      <div class="card-header d-flex justify-content-between align-items-center">
        Output:
        <button class="btn btn-secondary btn-sm" onclick="copyToClipboard()">Copy</button>
      </div>
      <div class="card-body">
        <pre id="output" class="mb-0" style="white-space: pre-wrap;"></pre>
      </div>
    </div>
  </div>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML)


@app.route("/generate", methods=["POST"])
def generate():
    components = request.form.get("components", "").strip()
    if not components:
        return "Please enter at least one ingredient.", 400
    try:
        return generate_recipe(components)
    except Exception:
        app.logger.exception("Gemini request failed")
        return "Something went wrong. Please try again.", 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)