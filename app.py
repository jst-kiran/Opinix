from flask import Flask, render_template, request, redirect, url_for
import pickle
import string

app = Flask(__name__)

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


# Text cleaning function
def clean_text(text):

    text = text.lower()

    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    return text


# Home Route
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        review = request.form["review"]

        review = clean_text(review)

        review_vector = vectorizer.transform([review])

        result = model.predict(review_vector)

        if result[0] == 1:
            prediction = "Positive 😊"
        else:
            prediction = "Negative 😡"

        # Redirect to result page
        return redirect(
            url_for(
                "result",
                prediction=prediction
            )
        )

    return render_template("index.html")


# Result Route
@app.route("/result")
def result():

    prediction = request.args.get("prediction")

    return render_template(
        "index.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run(debug=True)