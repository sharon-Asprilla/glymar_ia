import os
from datetime import datetime


def generate_website(prompt, username):

    project_name = username + "_" + datetime.now().strftime("%Y%m%d%H%M%S")

    project_path = os.path.join("generated_sites", project_name)

    os.makedirs(project_path, exist_ok=True)
    os.makedirs(os.path.join(project_path, "css"), exist_ok=True)
    os.makedirs(os.path.join(project_path, "js"), exist_ok=True)
    os.makedirs(os.path.join(project_path, "images"), exist_ok=True)

    html = f"""<!DOCTYPE html>
<html lang="es">

<head>

<meta charset="UTF-8">

<title>{prompt}</title>

<link rel="stylesheet" href="css/style.css">

</head>

<body>

<h1>{prompt}</h1>

<p>Este sitio fue generado automáticamente por AI Website Builder.</p>

<script src="js/script.js"></script>

</body>

</html>
"""

    css = """
body{

font-family:Arial;

background:#f5f5f5;

text-align:center;

padding:50px;

}

h1{

color:#2196F3;

}
"""

    js = """
console.log("Sitio generado correctamente.");
"""

    with open(project_path + "/index.html", "w", encoding="utf-8") as file:
        file.write(html)

    with open(project_path + "/css/style.css", "w", encoding="utf-8") as file:
        file.write(css)

    with open(project_path + "/js/script.js", "w", encoding="utf-8") as file:
        file.write(js)

    return project_path