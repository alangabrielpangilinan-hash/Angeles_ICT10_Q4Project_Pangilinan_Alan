from pyscript import document

classmates = [
    {"name": "Ryle", "section": "Emerald", "subject": "VE"},
    {"name": "Jack", "section": "Ruby", "subject": "CAT"},
    {"name": "John", "section": "Ruby", "subject": "PE"},
    {"name": "Brent", "section": "Emerald", "subject": "TLE"},
    {"name": "Kyle", "section": "Ruby", "subject": "MUSIC"},
    {"name": "Mary", "section": "Emerald", "subject": "ICT"},
]

def show_classmates(e=None):
    output = document.getElementById("output")
    if output:
        html = ""
        for c in classmates:
            html += f"<p>Hi! I am {c['name']} from {c['section']}. My favorite subject is {c['subject']}.</p>"
        output.innerHTML = html

def add_classmate(e=None):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name and section and subject:
        classmates.append({"name": name, "section": section, "subject": subject})
        show_classmates()

attendance = {
    "Monday": 0,
    "Tuesday": 0,
    "Wednesday": 0,
    "Thursday": 0,
    "Friday": 0
}

def add_attendance(e=None):
    day = document.getElementById("day").value
    absences = document.getElementById("absences").value

    if absences != "":
        attendance[day] = int(absences)

    output = document.getElementById("attendance_output")

    if output:
        html = ""
        for d, val in attendance.items():
            html += f"<p>{d}: {val} absences</p>"
        output.innerHTML = html

photos = [
    {"img": "JCO.jpg", "title": "JCO Aid Activity"},
    {"img": "Food_fair.jpg", "title": "Food Fair"},
    {"img": "jco_bike.jpg", "title": "JCO Bamboo Bike"},
    {"img": "River.jpg", "title": "River Clean Up"},
    {"img": "Cooking.jpg", "title": "Cooking Activity"},
    {"img": "Repelling.jpg", "title": "JCO Repelling Activity"},
    {"img": "Drone.jpg", "title": "Drone Activity"},
    {"img": "Rope.jpg", "title": "Rope Tying Activity"}
]

def load_gallery():
    gallery = document.getElementById("gallery")
    if gallery:
        html = ""
        for p in photos:
            html += f"""
            <div class='card'>
                <img src='{p['img']}'>
                <div class='caption'>{p['title']}</div>
            </div>
            """
        gallery.innerHTML = html

load_gallery()