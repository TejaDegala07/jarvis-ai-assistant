import os
import subprocess


BASE_DIR = os.path.join(
    os.getcwd(),
    "generated_projects"
)


def create_folder_structure(
    project_name,
    folders
):

    project_path = os.path.join(
        BASE_DIR,
        project_name
    )

    os.makedirs(
        project_path,
        exist_ok=True
    )

    for folder in folders:

        os.makedirs(
            os.path.join(
                project_path,
                folder
            ),
            exist_ok=True
        )

    return project_path


def create_html_project():

    project_name = "portfolio_website"

    project_path = os.path.join(
        BASE_DIR,
        project_name
    )

    os.makedirs(
        project_path,
        exist_ok=True
    )

    html = """<!DOCTYPE html>
<html>
<head>
    <title>Portfolio</title>
</head>
<body>

<h1>Hello Boss</h1>
<p>Portfolio Website</p>

</body>
</html>
"""

    css = """body{
    font-family: Arial;
}
"""

    js = """console.log("Jarvis project ready");
"""

    with open(
        os.path.join(
            project_path,
            "index.html"
        ),
        "w"
    ) as f:

        f.write(html)

    with open(
        os.path.join(
            project_path,
            "style.css"
        ),
        "w"
    ) as f:

        f.write(css)

    with open(
        os.path.join(
            project_path,
            "script.js"
        ),
        "w"
    ) as f:

        f.write(js)

    subprocess.Popen(
        ["code", project_path]
    )

    return (
        "Portfolio website "
        "created successfully."
    )


def create_dsa_project():

    folders = [
        "Arrays",
        "Strings",
        "Trees",
        "Graphs",
        "DP"
    ]

    path = create_folder_structure(
        "Java_DSA",
        folders
    )

    subprocess.Popen(
        ["code", path]
    )

    return (
        "DSA project "
        "structure created."
    )