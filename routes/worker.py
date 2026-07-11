from flask import Blueprint, render_template, session, redirect, request
from database import get_db

worker = Blueprint("worker", __name__)

@worker.route("/worker/dashboard")
def worker_dashboard():

    if "role" not in session or session["role"] != "worker":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM complaints
        WHERE worker_id=%s
        ORDER BY created_at DESC
    """, (session["user_id"],))
    complaints = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "worker/dashboard.html",
        complaints=complaints
    )

@worker.route("/worker/update/<int:id>", methods=["GET","POST"])
def update(id):

    if "role" not in session or session["role"] != "worker":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()
    if request.method == "POST":

        status = request.form["status"]

        cur.execute(
            "UPDATE complaints SET status=%s WHERE id=%s",
            (status,id)
        )

        conn.commit()
        cur.close()
        conn.close()

        return redirect("/worker/dashboard")

    cur.execute(
        "SELECT * FROM complaints WHERE id=%s",
        (id,)
    )
    complaint = cur.fetchone()

    cur.close()
    conn.close()

    return render_template(
        "worker/update.html",
        complaint=complaint
    )

@worker.route("/worker/view/<int:id>")
def view(id):

    if "role" not in session or session["role"] != "worker":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT complaints.*, users.name
        FROM complaints
        JOIN users
        ON complaints.user_id = users.id
        WHERE complaints.id=%s
    """, (id,))

    complaint = cur.fetchone()

    cur.close()
    conn.close()

    return render_template(
        "worker/view.html",
        complaint=complaint
    )

@worker.route("/worker/start/<int:id>")
def start_work(id):

    if "role" not in session or session["role"] != "worker":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "UPDATE complaints SET status=%s WHERE id=%s",
        ("In Progress", id)
    )

    conn.commit()

    cur.close()
    conn.close()

    return redirect(f"/worker/view/{id}")

@worker.route("/worker/resolve/<int:id>")
def resolve(id):

    if "role" not in session or session["role"] != "worker":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "UPDATE complaints SET status=%s WHERE id=%s",
        ("Resolved", id)
    )

    conn.commit()

    cur.close()
    conn.close()

    return redirect(f"/worker/view/{id}")