from flask import Flask, render_template, send_from_directory, session, redirect
from routes.auth import auth
from routes.citizen import citizen
from routes.complaint import complaint
from routes.admin import admin
from routes.worker import worker

app = Flask(__name__)
app.secret_key = "civic123"

@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

# Register all blueprints
app.register_blueprint(auth)
app.register_blueprint(citizen)
app.register_blueprint(complaint)
app.register_blueprint(admin)
app.register_blueprint(worker)

@app.route("/")
def home():
    return render_template("index.html")

# @app.route("/uploads/<filename>")
# def uploaded_file(filename):
#     # return send_from_directory("routes/uploads", filename)
#     return filename

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)