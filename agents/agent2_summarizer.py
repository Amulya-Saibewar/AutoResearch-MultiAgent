from core.gemini_client import ask_gemini

# ============================================================
# BUILD SYNTHESIS PROMPT
# ============================================================

def build_synthesis_prompt(
    topic,
    papers
):

    paper_block = ""

    for idx, paper in enumerate(
        papers,
        start=1
    ):

        paper_block += f"""

Paper {idx}

Title:
{paper['title']}

Abstract:
{paper['abstract']}

"""

    return f"""
Research Topic:

{topic}

Below are retrieved research papers.

Create a concise literature synthesis.

Include:

1. Overall findings
2. Common trends
3. Key disagreements
4. Research gaps
5. Final conclusion

Keep it concise and academic.

Papers:
{paper_block}
"""


# ============================================================
# RUN AGENT 2
# ============================================================

def run_agent2(
    topic,
    papers,
    logger
):

    logger.log("=" * 60)

    logger.log("AGENT 2 STARTED")

    logger.log("=" * 60)

    if not papers:

        logger.log(
            "No papers available for synthesis."
        )

        return {
            "summary": "No papers available."
        }

    # ========================================================
    # PROMPT
    # ========================================================

    prompt = build_synthesis_prompt(
        topic,
        papers
    )

    logger.log(
        "Generating literature synthesis..."
    )

    # ========================================================
    # GEMINI SYNTHESIS
    # ========================================================

    synthesis = ask_gemini(

        prompt=prompt,

        logger=logger,

        label="Literature Synthesis"
    )

    # ========================================================
    # SAVE OUTPUTS
    # ========================================================

    logger.save_text(
        "literature_synthesis.txt",
        synthesis
    )

    markdown = f"""
# Literature Synthesis

## Research Topic

{topic}

---

## Synthesis

{synthesis}
"""

    logger.save_markdown(
        "literature_synthesis.md",
        markdown
    )

    logger.save_agent_output(
        "agent2_synthesizer",
        synthesis
    )

    logger.log(
        "Literature synthesis completed."
    )

    logger.log("=" * 60)

    logger.log("AGENT 2 COMPLETED")

    logger.log("=" * 60)

    return {
        "summary": synthesis
    }