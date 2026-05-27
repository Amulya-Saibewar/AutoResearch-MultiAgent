import os
import json

from datetime import datetime


class ResearchLogger:

    def __init__(self, session_path):

        self.session_path = session_path

        # ====================================================
        # PATHS
        # ====================================================

        self.logs_path = os.path.join(
            session_path,
            "logs.txt"
        )

        self.agent_output_path = os.path.join(
            session_path,
            "agent_outputs"
        )

        # ====================================================
        # CREATE DIRS
        # ====================================================

        os.makedirs(
            self.agent_output_path,
            exist_ok=True
        )

        # ====================================================
        # SESSION METADATA
        # ====================================================

        self.start_time = datetime.now()

    # ========================================================
    # INTERNAL PATH HELPER
    # ========================================================

    def _path(self, filename):

        return os.path.join(
            self.session_path,
            filename
        )

    # ========================================================
    # WRITE LOG
    # ========================================================

    def log(self, message):

        timestamp = datetime.now().strftime(
            "%H:%M:%S"
        )

        formatted = (
            f"[{timestamp}] {message}"
        )

        # Console output

        print(formatted)

        # File output

        with open(

            self.logs_path,

            "a",

            encoding="utf-8"

        ) as f:

            f.write(formatted + "\n")

    # ========================================================
    # SAVE AGENT OUTPUT
    # ========================================================

    def save_agent_output(
        self,
        agent_name,
        content
    ):

        path = os.path.join(

            self.agent_output_path,

            f"{agent_name}.txt"
        )

        with open(

            path,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(content)

    # ========================================================
    # SAVE JSON
    # ========================================================

    def save_json(
        self,
        filename,
        data
    ):

        path = self._path(filename)

        with open(

            path,

            "w",

            encoding="utf-8"

        ) as f:

            json.dump(

                data,

                f,

                indent=4,

                ensure_ascii=False
            )

    # ========================================================
    # SAVE MARKDOWN
    # ========================================================

    def save_markdown(
        self,
        filename,
        content
    ):

        path = self._path(filename)

        with open(

            path,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(content)

    # ========================================================
    # SAVE TEXT
    # ========================================================

    def save_text(
        self,
        filename,
        content
    ):

        path = self._path(filename)

        with open(

            path,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(content)

    # ========================================================
    # SESSION SUMMARY
    # ========================================================

    def finalize(self):

        end_time = datetime.now()

        duration = (
            end_time - self.start_time
        )

        summary = {

            "started_at":
                str(self.start_time),

            "ended_at":
                str(end_time),

            "duration":
                str(duration)
        }

        self.save_json(
            "session_summary.json",
            summary
        )