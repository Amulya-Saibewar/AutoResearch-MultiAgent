from core.gemini_client import ask_gemini

# ============================================================
# BUILD EXPERIMENT PROMPT
# ============================================================

def build_experiment_prompt(
    topic,
    synthesis,
    hypotheses
):

    return f"""
Research Topic:

{topic}

Literature Synthesis:

{synthesis}

Research Hypotheses:

{hypotheses}

Design concise research experiments.

Include:

1. Experimental objectives
2. Datasets or benchmarks
3. Evaluation metrics
4. Baselines
5. Expected outcomes
6. Potential limitations

Keep the response concise and academic.
"""


# ============================================================
# RUN AGENT 4
# ============================================================

def run_agent4(
    topic,
    synthesis,
    hypotheses,
    logger
):

    logger.log("=" * 60)

    logger.log("AGENT 4 STARTED")

    logger.log("=" * 60)

    logger.log(
        "Designing research experiments..."
    )

    # ========================================================
    # PROMPT
    # ========================================================

    prompt = build_experiment_prompt(

        topic=topic,

        synthesis=synthesis,

        hypotheses=hypotheses
    )

    # ========================================================
    # GEMINI GENERATION
    # ========================================================

    output = ask_gemini(

        prompt=prompt,

        logger=logger,

        label="Experiment Design"
    )

    # ========================================================
    # SAVE OUTPUTS
    # ========================================================

    logger.save_text(
        "experiment_design.txt",
        output
    )

    markdown = f"""
# Experiment Design

## Research Topic

{topic}

---

## Proposed Experiments

{output}
"""

    logger.save_markdown(
        "experiment_design.md",
        markdown
    )

    logger.save_agent_output(
        "agent4_experiment",
        output
    )

    logger.log(
        "Experiment design completed."
    )

    logger.log("=" * 60)

    logger.log("AGENT 4 COMPLETED")

    logger.log("=" * 60)

    return {
        "experiments": output
    }