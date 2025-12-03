from pyscript import display, document


club_data = {
    "Robotics Club": """Robotics Club
Description: Design, build, and program robots for competitions.
Meeting Time: Every Tuesday 2:30–4:30 PM
Location: Computer Lab
Advisor: Ms. Pasco
Number of Members: 18
Category: Academic""",

    "Arts Club": """Arts Club
Description: Painting, drawing, crafts, and creative design.
Meeting Time: Every Monday 2:30–4:00 PM
Location: Arts Room
Advisor: Ms. Suarez
Number of Members: 25
Category: Non-Academic""",

    "Science Club": """Science Club
Description: Experiments, research projects, and science fairs.
Meeting Time: Tuesday 2:30–4:00 PM
Location: Science Lab
Advisor: Mr. Calpo
Number of Members: 30
Category: Academic""",
}

def show_info(e):
    club = document.getElementById("clubSelect").value
    info = club_data.get(club, "No information available.")
    document.getElementById("output-container").innerText = info