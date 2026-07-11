from flask import Blueprint, render_template, request, redirect, session
from werkzeug.utils import secure_filename
from database import get_db
from supabase_client import supabase
import os
import uuid

complaint = Blueprint("complaint", __name__)

UPLOAD_FOLDER = "D:/civic_issue_reporter/routes/uploads"


@complaint.route("/report", methods=["GET", "POST"])
def report():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        title = request.form["title"]
        category = request.form["category"]
        description = request.form["description"]
        location = request.form["location"]

        image = request.files["image"]

        # filename = secure_filename(image.filename)
        # image.save(os.path.join(UPLOAD_FOLDER, filename))
        original_filename = secure_filename(image.filename)

        extension = os.path.splitext(original_filename)[1]

        filename = f"{uuid.uuid4().hex}{extension}"
        image_data = image.read()

        supabase.storage.from_("uploads").upload(
            path=filename,
            file=image_data,
            file_options={
                "content-type": image.mimetype
            }
        )
        image_url = supabase.storage.from_("uploads").get_public_url(filename)

        # image.save(os.path.join(UPLOAD_FOLDER, filename))

        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
        INSERT INTO complaints (title,description,category,image,location,status,user_id) VALUES(%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            title,
            description,
            category,
            # filename,
            image_url,
            location,
            'Pending',
            session["user_id"]
        ))

        conn.commit()
        cur.close()
        conn.close()

        return redirect("/dashboard")

    return render_template("report.html")


@complaint.route("/history")
def history():

    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT complaints.*,users.name  FROM complaints JOIN users ON complaints.user_id = users.id
        WHERE complaints.user_id=%s
        ORDER BY complaints.created_at DESC
    """, (session["user_id"],))
    complaints = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        "history.html",
        complaints=complaints
    )


@complaint.route("/complaint/<int:id>")
def complaint_details(id):

    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM complaints WHERE id=%s",
        (id,)
    )

    complaint = cur.fetchone()

    cur.close()
    conn.close()

    return render_template(
        "complaint_detail.html",
        complaint=complaint
    )

@complaint.route("/complaint/view/<int:id>")
def view_complaint(id):

    if "user_id" not in session:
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
        "view_complaint.html",
        complaint=complaint
    )