from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_patient(name):
    conn = sqlite3.connect("C:/Users/DELL/OneDrive/Desktop/MPI.db")
    cursor = conn.cursor()

    cursor.execute("ATTACH DATABASE 'C:/Users/DELL/OneDrive/Desktop/HospitalA.db' AS hospA")
    cursor.execute("ATTACH DATABASE 'C:/Users/DELL/OneDrive/Desktop/HospitalB.db' AS hospB")

    query = """
    SELECT 
        m.name,
        m.dob,
        a.disease,
        b.disease
    FROM MPI m
    LEFT JOIN hospA.patients_A a 
        ON m.hospital_A_id = a.patient_id
    LEFT JOIN hospB.patients_B b 
        ON m.hospital_B_id = b.patient_id
    WHERE m.name = ?
    """

    cursor.execute(query, (name,))
    result = cursor.fetchone()
    conn.close()

    return result

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    status = ""

    if request.method == "POST":
        name = request.form["name"]
        data = get_patient(name)

        if data:
            if data[2] and data[3]:
                status = "Fully Linked Record"
            elif data[2] or data[3]:
                status = "Partial Record"
        else:
            status = "Patient Not Found"

    return render_template("index.html", data=data, status=status)

app.run(debug=True)