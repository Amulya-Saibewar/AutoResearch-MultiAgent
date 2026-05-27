import os

from datetime import datetime

from core.config import SESSION_DIR

# ============================================================
# CREATE SESSION DIRECTORY
# ============================================================

def create_session():

    # ========================================================
    # TIMESTAMP
    # ========================================================

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    # ========================================================
    # SESSION PATH
    # ========================================================

    session_path = os.path.join(
        SESSION_DIR,
        f"session_{timestamp}"
    )

    # ========================================================
    # CREATE DIRECTORY
    # ========================================================

    os.makedirs(
        session_path,
        exist_ok=True
    )

    # ========================================================
    # CREATE DEFAULT SUBFOLDERS
    # ========================================================

    os.makedirs(
        os.path.join(
            session_path,
            "agent_outputs"
        ),
        exist_ok=True
    )

    os.makedirs(
        os.path.join(
            session_path,
            "papers"
        ),
        exist_ok=True
    )

    os.makedirs(
        os.path.join(
            session_path,
            "reports"
        ),
        exist_ok=True
    )

    return session_path