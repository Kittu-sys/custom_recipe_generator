# 🍳 Custom Recipe Generator

A Flask web app that suggests a recipe from the ingredients you have at home.
Enter a few items, and the app uses the Google Gemini API to generate a
recipe name, step-by-step instructions, and a fun fact.

🔗 **Live demo:** https://custom-recipe-generator-e5au.onrender.com
*(Hosted on a free tier, so the first load may take about a minute. if you see a "high demand/unavailable" error from rhe AI server,
  please try again after a few minutes.)*

## Features

- Generates a recipe from any ingredients you type
- Always assumes basic pantry items (haldi, chilli powder, garam masala, oil, etc.)
- Returns a recipe name, step-by-step method, and a fun fact
- One-click **Copy** button for the generated recipe
- Input validation and error handling

## Tech Stack

- **Backend:** Python, Flask
- **AI:** Google Gemini API (`google-genai`)
- **Frontend:** HTML, JavaScript (fetch/async), Bootstrap 5
- **Deployment:** Render

## How It Works

1. The user enters ingredients in the form.
2. JavaScript sends them to the `/generate` route using `fetch` (no page reload).
3. Flask builds a prompt and sends it to the Gemini API.
4. The generated recipe is returned and shown on the page.

## Setup (run locally)

1. Clone the repository:
   ```bash
   git clone https://github.com/<kittu-sys>/<custom_recipe_generator>.git
   cd <custom_recipe_generator>
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Get a free API key from [Google AI Studio](https://aistudio.google.com)
   and set it as an environment variable named `GEMINI_API_KEY`
   (or put `GEMINI_API_KEY=your-key` in a `.env` file).
5. Run the app:
   ```bash
   python app.py
   ```
6. Open `http://localhost:8080` in your browser.

## Project Structure

```
├── app.py              # Flask app, routes, Gemini call, HTML template
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## Security

The API key is read from an environment variable and is never stored in the
code or committed to the repository.

## Future Improvements

- Veg / non-veg and cuisine filters
- Save favourite recipes
- Rate limiting
- Dockerize the app

## Author

kittu-sys · [GitHub](https://github.com/Rupa Yadav) 