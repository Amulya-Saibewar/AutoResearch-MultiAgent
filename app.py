import streamlit as st

from utils.file_manager import create_session

from core.logger import ResearchLogger

from agents.agent1_retriever import run_agent1

from agents.agent2_summarizer import run_agent2

from agents.agent3_hypothesis import run_agent3

from agents.agent4_experiment import run_agent4

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(

    page_title="AutoResearch",

    page_icon="🔬",

    layout="wide"
)

# ============================================================
# HEADER
# ============================================================

st.title("🔬 AutoResearch")

st.caption(
    "AI-powered autonomous research assistant"
)

# ============================================================
# INPUT
# ============================================================

topic = st.text_input(

    "Enter Research Topic",

    value=(
        "Does larger model size always "
        "lead to better NLP performance?"
    )
)

# ============================================================
# RUN BUTTON
# ============================================================

if st.button(
    "Start Research",
    use_container_width=True
):

    # ========================================================
    # SESSION
    # ========================================================

    session_path = create_session()

    logger = ResearchLogger(
        session_path
    )

    logger.log(
        "Research session started."
    )

    # ========================================================
    # UI PLACEHOLDERS
    # ========================================================

    status_box = st.empty()

    progress_bar = st.progress(0)

    # ========================================================
    # PIPELINE
    # ========================================================

    with st.spinner(
        "Running autonomous research pipeline..."
    ):

        # ====================================================
        # AGENT 1
        # ====================================================

        status_box.info(
            "Agent 1: Retrieving papers..."
        )

        progress_bar.progress(20)

        papers = run_agent1(

            topic=topic,

            logger=logger
        )

        # ====================================================
        # AGENT 2
        # ====================================================

        status_box.info(
            "Agent 2: Synthesizing literature..."
        )

        progress_bar.progress(45)

        synthesis = run_agent2(

            topic=topic,

            papers=papers,

            logger=logger
        )

        # ====================================================
        # AGENT 3
        # ====================================================

        status_box.info(
            "Agent 3: Generating hypotheses..."
        )

        progress_bar.progress(70)

        hypotheses = run_agent3(

            topic=topic,

            synthesis=synthesis["summary"],

            logger=logger
        )

        # ====================================================
        # AGENT 4
        # ====================================================

        status_box.info(
            "Agent 4: Designing experiments..."
        )

        progress_bar.progress(90)

        experiments = run_agent4(

            topic=topic,

            synthesis=synthesis["summary"],

            hypotheses=hypotheses["hypotheses"],

            logger=logger
        )

        # ====================================================
        # FINALIZE
        # ====================================================

        logger.finalize()

    # ========================================================
    # COMPLETE
    # ========================================================

    progress_bar.progress(100)

    status_box.success(
        "Autonomous research pipeline completed."
    )

    # ========================================================
    # METRICS
    # ========================================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Retrieved Papers",
            len(papers)
        )

    with col2:

        st.metric(
            "Research Agents",
            4
        )

    with col3:

        st.metric(
            "Pipeline Status",
            "Completed"
        )

    # ========================================================
    # SYNTHESIS
    # ========================================================

    st.subheader(
        "📚 Literature Synthesis"
    )

    st.markdown(
        synthesis["summary"]
    )

    # ========================================================
    # HYPOTHESES
    # ========================================================

    st.subheader(
        "🧠 Research Hypotheses"
    )

    st.markdown(
        hypotheses["hypotheses"]
    )

    # ========================================================
    # EXPERIMENTS
    # ========================================================

    st.subheader(
        "🧪 Experiment Design"
    )

    st.markdown(
        experiments["experiments"]
    )

    # ========================================================
    # PAPERS
    # ========================================================

    st.subheader(
        "📄 Retrieved Papers"
    )

    if not papers:

        st.warning(
            "No papers retrieved."
        )

    else:

        for idx, paper in enumerate(
            papers,
            start=1
        ):

            with st.expander(
                f"{idx}. {paper['title']}"
            ):

                st.write(
                    f"**Authors:** "
                    f"{paper['authors']}"
                )

                st.write(
                    f"**Year:** "
                    f"{paper['year']}"
                )

                st.write(
                    "### Abstract"
                )

                st.write(
                    paper["abstract"]
                )

                st.markdown(
                    f"[Read Paper]"
                    f"({paper['url']})"
                )

    # ========================================================
    # SESSION INFO
    # ========================================================

    st.divider()

    st.caption(
        f"Session saved to: "
        f"{session_path}"
    )