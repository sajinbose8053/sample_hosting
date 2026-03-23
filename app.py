from flask import Flask, request,render_template

app = Flask(__name__)

@app.route("/",methods = ["GET","POST"])
def home():
    name = request.args.get("name")
    print(name)
    username=request.form("name")
    password = request.form("password")
    return render_template("hi.html")
'''
@app.route("/login")
def login():

    return render_template("hi.html")
'''
if __name__ == "__main__":
    app.run(debug=True)