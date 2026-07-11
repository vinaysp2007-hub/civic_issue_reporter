from flask import Blueprint, render_template, session, redirect
from database import get_db

citizen = Blueprint("citizen", __name__)

@citizen.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")


    conn = get_db()
    cur = conn.cursor()
    email=str(session['email'])
    cur.execute("SELECT * FROM users WHERE email=%s",[email])
    user=cur.fetchone()
     

    cur.execute(
    "SELECT COUNT(*) AS total FROM complaints WHERE user_id=%s",
    (session["user_id"],)
    )
    total = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE user_id=%s AND status='Pending'",
        (session["user_id"],)
    )
    pending = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE user_id=%s AND status='In Progress'",
        (session["user_id"],)
    )
    progress = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE user_id=%s AND status='Resolved'",
        (session["user_id"],)
    )
    resolved = cur.fetchone()[0]

    cur.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total=total,
        pending=pending,
        progress=progress,
        resolved=resolved
    )