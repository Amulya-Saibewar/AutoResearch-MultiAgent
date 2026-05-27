from core.gemini_client import ask_gemini

# ============================================================
# BUILD HYPOTHESIS PROMPT
# ============================================================

def build_hypothesis_prompt(
    topic,
    synthesis
):

    return f"""
Research Topic:

{topic}

Literature Synthesis:

{synthesis}

Generate:

1. 3 potential future research directions
2. 3 research hypotheses
3. 3 possible experiments
4. Key open research problems

Keep responses concise and research-oriented.
"""


# ============================================================
# RUN AGENT 3
# ============================================================

def run_agent3(
    topic,
    synthesis,
    logger
):

    logger.log("=" * 60)

    logger.log("AGENT 3 STARTED")

    logger.log("=" * 60)

    logger.log(
        "Generating hypotheses and "
        "future research directions..."
    )

    # ========================================================
    # PROMPT
    # ========================================================

    prompt = build_hypothesis_prompt(

        topic=topic,

        synthesis=synthesis
    )

    # ========================================================
    # GEMINI GENERATION
    # ========================================================

    output = ask_gemini(

        prompt=prompt,

        logger=logger,

        label="Hypothesis Generation"
    )

    # ========================================================
    # SAVE OUTPUTS
    # ========================================================

    logger.save_text(
        "research_hypotheses.txt",
        output
    )

    markdown = f"""
# Research Hypotheses & Future Directions

## Research Topic

{topic}

---

## Generated Insights

{output}
"""

    logger.save_markdown(
        "research_hypotheses.md",
        markdown
    )

    logger.save_agent_output(
        "agent3_hypothesis",
        output
    )

    logger.log(
        "Hypothesis generation completed."
    )

    logger.log("=" * 60)

    logger.log("AGENT 3 COMPLETED")

    logger.log("=" * 60)

    return {
        "hypotheses": output
    }