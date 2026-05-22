import os
import subprocess


def open_application(app_name):

    app_name = app_name.lower()

    # Try Windows start command
    try:

        subprocess.Popen(
            f'start "" "{app_name}"',
            shell=True
        )

        return True

    except:
        pass

    # Search Start Menu apps
    search_paths = [

        os.path.join(
            os.environ[
                "APPDATA"
            ],
            r"Microsoft\Windows"
            r"\Start Menu\Programs"
        ),

        r"C:\ProgramData\Microsoft"
        r"\Windows\Start Menu"
        r"\Programs"
    ]

    for base_path in search_paths:

        for root, dirs, files in os.walk(base_path):

            for file in files:

                if (
                    app_name
                    in file.lower()
                ) and (
                    file.endswith(".lnk")
                    or file.endswith(".exe")
                ):

                    path = os.path.join(
                        root,
                        file
                    )

                    os.startfile(path)

                    return True

    return False


def open_folder(folder_name):

    folder_map = {

        "desktop":
        os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        ),

        "downloads":
        os.path.join(
            os.path.expanduser("~"),
            "Downloads"
        ),

        "documents":
        os.path.join(
            os.path.expanduser("~"),
            "Documents"
        )
    }

    if folder_name in folder_map:

        os.startfile(
            folder_map[folder_name]
        )

        return True

    return False