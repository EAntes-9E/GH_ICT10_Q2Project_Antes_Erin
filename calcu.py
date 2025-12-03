from pyscript import document

def printing_data(e):
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    grades = [
        float(document.getElementById("science").value),
        float(document.getElementById("math").value),
        float(document.getElementById("english").value),
        float(document.getElementById("filipino").value),
        float(document.getElementById("ict").value),
        float(document.getElementById("pe").value),
    ]

    gwa = sum(grades) / len(grades)
    result = f"{fname} {lname} - GWA: {round(gwa, 2)}"

    document.getElementById("output").innerHTML = result