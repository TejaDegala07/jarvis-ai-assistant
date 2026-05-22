from commands.app_commands import (
    open_application,
    open_folder
)

from commands.browser_commands import (
    search_google
)

from commands.folder_commands import (
    create_folder,
    create_file
)

from commands.project_builder import (
    create_html_project,
    create_dsa_project
)

from brain.ai_router import ask_ai


def process_command(command):

    command = command.lower()

    # -------------------------
    # OPEN IN CHROME / WEBSITE
    # -------------------------
    if (
        "in chrome" in command
        or "open website" in command
    ):

        query = command

        query = (
            query
            .replace("open", "")
            .replace("search for", "")
            .replace("in chrome", "")
            .replace(
                "open that website",
                ""
            )
            .replace(
                "and open it",
                ""
            )
            .strip()
        )

        search_google(query)

        return (
            f"Opening {query} "
            f"in Chrome, boss."
        )

    # -------------------------
    # OPEN ANY APPLICATION
    # -------------------------
    elif "open" in command:

        app_name = (
            command
            .replace("open", "")
            .replace(
                "in my laptop",
                ""
            )
            .strip()
        )

        success = open_application(
            app_name
        )

        if success:

            return (
                f"Opening "
                f"{app_name}, boss."
            )

        # fallback to web search
        search_google(app_name)

        return (
            f"I could not find "
            f"{app_name}. "
            f"Searching online."
        )

    # -------------------------
    # GOOGLE SEARCH
    # -------------------------
    elif (
        "search for" in command
        or "google" in command
        or command.startswith(
            "search "
        )
    ):

        query = command

        query = (
            query
            .replace("search for", "")
            .replace("google", "")
            .replace("search", "")
            .replace("in chrome", "")
            .strip()
        )

        search_google(query)

        return (
            f"Searching for "
            f"{query}, boss."
        )

    # -------------------------
    # CREATE FOLDER
    # -------------------------
    # -------------------------

    # -------------------------
# CREATE FILE
# -------------------------
    elif (
        "create file" in command
        or "create a file" in command
        or "make file" in command
        or "new file" in command
    ):

        file_name = command

        remove_words = [

            "create file",
            "create a file",
            "make file",
            "new file",
            "with name",
            "named",
            "called",
            "on my desktop",
            "desktop"
        ]

        for word in remove_words:

            file_name = (
                file_name.replace(
                    word,
                    ""
                )
            )

        file_name = (
            file_name.strip()
        )

        if not file_name:
            file_name = "new_file"

        create_file(file_name)

        return (
            f"File "
            f"{file_name} "
            f"created on desktop."
        )
# CREATE FOLDER (SMART)
# -------------------------
    elif (
        "create folder" in command
        or "make folder" in command
        or "new folder" in command
        or "create a folder" in command
    ):

        folder_name = command

        words_to_remove = [

            "jarvis",
            "create folder",
            "create a folder",
            "make folder",
            "new folder",
            "named",
            "called",
            "on desktop",
            "in desktop",
            "for"
        ]

        for word in words_to_remove:

            folder_name = (
                folder_name.replace(
                    word,
                    ""
                )
            )

        folder_name = (
            folder_name.strip()
        )

        if not folder_name:
            folder_name = "New Folder"

        create_folder(folder_name)

        return (
            f"Folder "
            f"{folder_name} "
            f"created on desktop."
        )

    # -------------------------
    # PROJECT BUILDER
    # -------------------------
    elif (
        "portfolio website"
        in command
    ):

        return create_html_project()

    elif (
        "dsa project"
        in command
        or "java dsa"
        in command
    ):

        return create_dsa_project()

    # -------------------------
    # EXIT
    # -------------------------
    elif (
        "stop jarvis" in command
        or "goodbye" in command
        or "exit" in command
    ):

        return "Goodbye boss."
    
    # -------------------------
# ACTION DETECTION
# -------------------------
    action_words = [

        "open",
        "create",
        "make",
        "delete",
        "search",
        "close"
    ]

    if any(
        word in command
        for word in action_words
    ):

        return (
            "Boss, I understood "
            "the action but "
            "could not execute it yet."
        )

    # -------------------------
    # AI FALLBACK
    # -------------------------
    return ask_ai(command)