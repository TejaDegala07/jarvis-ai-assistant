import os


def create_folder(folder_name):

    desktop = os.path.join(
        os.path.expanduser("~"),
        "Desktop"
    )

    folder_path = os.path.join(
        desktop,
        folder_name
    )

    os.makedirs(
        folder_path,
        exist_ok=True
    )

    return folder_path


def create_file(file_name):

    desktop = os.path.join(
        os.path.expanduser("~"),
        "Desktop"
    )

    # Add txt extension if missing
    if "." not in file_name:

        file_name += ".txt"

    file_path = os.path.join(
        desktop,
        file_name
    )

    with open(
        file_path,
        "w"
    ) as file:

        file.write(
            f"{file_name} created by Jarvis"
        )

    return file_path