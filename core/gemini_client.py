import time
import random

from google import genai

from core.config import (

    GEMINI_API_KEY,

    MODEL_NAME,

    GEMINI_REQUEST_DELAY,

    GEMINI_RETRY_DELAY,

    GEMINI_MAX_RETRIES
)

# ============================================================
# VALIDATE API KEY
# ============================================================

if not GEMINI_API_KEY:

    raise ValueError(
        "GEMINI_API_KEY not found in .env"
    )

# ============================================================
# CREATE CLIENT
# ============================================================

client = genai.Client(
    api_key=GEMINI_API_KEY
)

# ============================================================
# GEMINI REQUEST
# ============================================================

def ask_gemini(
    prompt,
    logger=None,
    label="Gemini"
):

    for attempt in range(GEMINI_MAX_RETRIES):

        try:

            if logger:

                logger.log(
                    f"[Gemini] {label} "
                    f"(Attempt {attempt+1})"
                )

            # =================================================
            # POLITE FREE-TIER DELAY
            # =================================================

            time.sleep(
                GEMINI_REQUEST_DELAY
            )

            # =================================================
            # GENERATION
            # =================================================

            response = client.models.generate_content(

                model=MODEL_NAME,

                contents=prompt,

                config={

                    # Lower randomness
                    # Better consistency

                    "temperature": 0.3,

                    # Keep outputs concise

                    "max_output_tokens": 512,
                }
            )

            # =================================================
            # SAFE TEXT EXTRACTION
            # =================================================

            if not response.text:

                raise Exception(
                    "Empty Gemini response."
                )

            text = response.text.strip()

            return text

        except Exception as e:

            error_message = str(e)

            if logger:

                logger.log(
                    f"[Gemini ERROR] "
                    f"{error_message}"
                )

            # =================================================
            # RETRYABLE ERRORS
            # =================================================

            retryable = (

                "429" in error_message

                or "503" in error_message

                or "RESOURCE_EXHAUSTED"
                in error_message

                or "UNAVAILABLE"
                in error_message
            )

            if retryable:

                if attempt < GEMINI_MAX_RETRIES - 1:

                    wait = (

                        GEMINI_RETRY_DELAY

                        + random.uniform(0, 3)
                    )

                    if logger:

                        logger.log(
                            f"[Gemini] Cooling down "
                            f"{wait:.0f}s before retry..."
                        )

                    time.sleep(wait)

                else:

                    raise Exception(
                        "Gemini failed after retries."
                    )

            else:

                raise Exception(error_message)