from flask import Flask, request,render_template

app = Flask(__name__)

@app.route("/")
def home():
    name = request.args.get("name")
    return f"hello {name}"
'''
@app.route("/login")
def login():

    return render_template("hi.html")
'''
if __name__ == "__main__":
    app.run(debug=True)