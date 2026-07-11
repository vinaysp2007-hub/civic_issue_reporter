from flask import make_response,Blueprint, render_template, request, redirect, session
from database import get_db

admin = Blueprint("admin", __name__)

@admin.route("/admin/dashboard")
def admin_dashboard():

    if "role" not in session or session["role"] != "admin":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
    "SELECT id, name FROM users WHERE role='worker'"
    )
    workers = cur.fetchall()

    cur.execute(
        "SELECT COUNT(*) FROM complaints"
    )
    total = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Pending'"
    )
    pending = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='In Progress'"
    )
    progress = cur.fetchone()[0]

    cur.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Resolved'"
    )
    resolved = cur.fetchone()[0]

    cur.close()
    conn.close()

    # return render_template(
    #     "admin/dashboard.html",
    #     total=total,
    #     pending=pending,
    #     progress=progress,
    #     resolved=resolved
    # )
    response = make_response(render_template(
        "admin/dashboard.html",
        total=total,
        pending=pending,
        progress=progress,
        resolved=resolved
    ))

    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response

@admin.route("/admin/complaints")
def all_complaints():

    if "role" not in session or session["role"] != "admin":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT complaints.*, users.name FROM complaints JOIN users ON complaints.user_id = users.id ORDER BY created_at DESC
    """
    )
    complaints = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "admin/complaint.html",
        complaints=complaints
    )

@admin.route("/admin/update/<int:id>", methods=["GET", "POST"])
def update_status(id):

    if "role" not in session or session["role"] != "admin":
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":

        worker_id = request.form["worker_id"]

        cur.execute("""
        UPDATE complaints
        SET
            worker_id=%s,
            status='Assigned'
        WHERE id=%s
        """, (worker_id, id))

        conn.commit()

        return redirect("/admin/complaints")

    # Complaint details
    cur.execute(
        "SELECT * FROM complaints WHERE id=%s",
        (id,)
    )
    complaint = cur.fetchone()

    # Worker list
    cur.execute(
        "SELECT id, name FROM users WHERE role='worker'"
    )
    workers = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "admin/update.html",
        complaint=complaint,
        workers=workers
    )
