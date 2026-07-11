from flask import Blueprint, render_template, request, redirect, session
from database import get_db

auth = Blueprint("auth", __name__)

# Login
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user=cur.fetchone()
        conn.close()

        if user:
            
            print ('data :',  user[0])
            session["user_id"] = user[0]
            session["email"] = user[2]
            session["role"] = user[4]

            

            if user[4] == "admin":
                return redirect("/admin/dashboard")
            elif user[4] == "worker":
                return redirect("/worker/dashboard")
            else:
                print ('userdata :',  session["user_id"])
                return redirect("/dashboard")

        return "Invalid Email or Password"

    return render_template("login.html")


# Register
@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
        "INSERT INTO users(name, email, password, role) VALUES (%s, %s, %s, %s)",
        (name, email, password, "citizen")
        )
        conn.commit()
        cur.close()
        conn.close()

        return redirect("/login")

    return render_template("register.html")