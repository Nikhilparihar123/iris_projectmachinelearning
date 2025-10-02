from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Load trained Iris model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(model_path)

# Mapping target classes
flower_classes = ['Setosa', 'Versicolor', 'Virginica']

@app.route("/")
def index():
    return render_template("index.html")  # Serve frontend HTML

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get input values from form
        sepal_length = float(request.form['sepal_length'])
        sepal_width = float(request.form['sepal_width'])
        petal_length = float(request.form['petal_length'])
        petal_width = float(request.form['petal_width'])

        # Make prediction
        prediction = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])
        result = flower_classes[prediction[0]]

        return {"result": f"This flower is {result} 🌸"}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    app.run(debug=True)
