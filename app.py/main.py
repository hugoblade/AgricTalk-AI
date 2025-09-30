from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Allow frontend to call API

# Example dictionary for mock translations (replace with real API model later)
translations ={
    "bemba": "Mock Bemba Translation",
    "tonga": "Mock Tonga Translation",
    "nyanja": "Mock Nyanja Translation",
    "lozi": "Mock Lozi Translation",
    "english": "Mock English Translation",
}

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get.json()
    text = data.get("text", "")
    lang = data.get("lang", "english")

    if not text:
        return jsonify({"error": "No text provided"}), 400

    # Simulate translation output
    result:str = f"{translations.get(lang, 'Unknown')} of '(text)'"

    return jsonify({"translated": result})

if __name__ == "__app__": app.run(debug=True, port=5000)


