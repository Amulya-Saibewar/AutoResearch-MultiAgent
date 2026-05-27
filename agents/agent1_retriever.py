import time

from core.gemini_client import ask_gemini

from core.arxiv_client import fetch_arxiv

from core.json_utils import safe_json

from core.prompts import (
    initial_query_prompt,
    retry_query_prompt
)

from core.config import (

    TARGET_PAPERS,

    SCORE_THRESHOLD,

    MAX_RETRIES,

    FETCH_PER_QUERY,

    MAX_RETRY_QUERIES
)

# ============================================================
# LIGHTWEIGHT KEYWORD SCORING
# ============================================================

SCORING_KEYWORDS = [

    "scaling",

    "scale",

    "parameter",

    "benchmark",

    "performance",

    "language model",

    "large model",

    "transformer",

    "nlp",

    "llm"
]

# ============================================================
# INITIAL QUERY GENERATION
# ============================================================

def generate_initial_queries(
    topic,
    logger
):

    prompt = initial_query_prompt(topic)

    raw = ask_gemini(

        prompt=prompt,

        logger=logger,

        label="Generating Initial Queries"
    )

    parsed = safe_json(raw)

    # ========================================================
    # HANDLE BOTH LIST + DICT
    # ========================================================

    if isinstance(parsed, dict):

        queries = parsed.get(
            "queries",
            []
        )

    else:

        queries = parsed

    # ========================================================
    # CLEAN
    # ========================================================

    queries = [

        str(q).replace('"', '').strip()

        for q in queries

        if isinstance(q, str)
    ]

    queries = queries[:3]

    logger.log(
        f"Generated {len(queries)} initial queries."
    )

    for idx, query in enumerate(
        queries,
        start=1
    ):

        logger.log(
            f"[Initial Query {idx}] {query}"
        )

    return queries


# ============================================================
# RETRY QUERY GENERATION
# ============================================================

def generate_retry_queries(
    topic,
    previous_queries,
    attempt,
    logger
):

    prompt = retry_query_prompt(

        topic=topic,

        rejected_papers=[],

        previous_queries=previous_queries,

        score_threshold=SCORE_THRESHOLD,

        attempt=attempt,

        max_retries=MAX_RETRIES
    )

    raw = ask_gemini(

        prompt=prompt,

        logger=logger,

        label=f"Retry Query Generation ({attempt})"
    )

    parsed = safe_json(raw)

    # ========================================================
    # HANDLE BOTH LIST + DICT
    # ========================================================

    if isinstance(parsed, dict):

        queries = parsed.get(
            "queries",
            []
        )

    else:

        queries = parsed

    # ========================================================
    # CLEAN
    # ========================================================

    queries = [

        str(q).replace('"', '').strip()

        for q in queries

        if isinstance(q, str)
    ]

    queries = queries[:MAX_RETRY_QUERIES]

    logger.log(
        f"Generated {len(queries)} retry queries."
    )

    return queries


# ============================================================
# LIGHTWEIGHT LOCAL PAPER SCORING
# ============================================================

def score_papers(
    candidates,
    logger
):

    if not candidates:
        return []

    logger.log(
        "Using lightweight local scoring."
    )

    scored = []

    for paper in candidates:

        text = (

            paper["title"]
            + " "
            + paper["abstract"]

        ).lower()

        score = 0

        for keyword in SCORING_KEYWORDS:

            if keyword in text:

                score += 1

        # ====================================================
        # NORMALIZE SCORE
        # ====================================================

        score = min(10, score + 3)

        scored.append(
            (score, paper)
        )

    scored.sort(
        key=lambda x: x[0],
        reverse=True
    )

    return scored


# ============================================================
# MAIN AGENT 1
# ============================================================

def run_agent1(
    topic,
    logger
):

    logger.log("=" * 60)

    logger.log("AGENT 1 STARTED")

    logger.log("=" * 60)

    logger.log(
        f"Research Topic: {topic}"
    )

    good_papers = []

    seen_titles = set()

    all_queries = []

    attempt = 0

    # ========================================================
    # INITIAL QUERIES
    # ========================================================

    current_queries = generate_initial_queries(
        topic,
        logger
    )

    while (

        len(good_papers) < TARGET_PAPERS

        and attempt <= MAX_RETRIES

    ):

        logger.log(
            f"Starting retrieval round {attempt}"
        )

        all_queries.extend(current_queries)

        round_candidates = []

        # ====================================================
        # FETCH PAPERS
        # ====================================================

        for query in current_queries:

            fetched = fetch_arxiv(

                query=query,

                n=FETCH_PER_QUERY,

                exclude_titles=seen_titles,

                logger=logger
            )

            logger.log(
                f"Fetched {len(fetched)} papers "
                f"for query: {query}"
            )

            for paper in fetched:

                seen_titles.add(
                    paper["title"]
                    .lower()
                    .strip()
                )

            round_candidates.extend(
                fetched
            )

        logger.log(
            f"Total fetched papers: "
            f"{len(round_candidates)}"
        )

        # ====================================================
        # DEDUPLICATION
        # ====================================================

        deduped = []

        round_seen = set()

        for paper in round_candidates:

            key = (
                paper["title"]
                .lower()
                .strip()
            )

            if key not in round_seen:

                round_seen.add(key)

                deduped.append(paper)

        logger.log(
            f"Papers after deduplication: "
            f"{len(deduped)}"
        )

        # ====================================================
        # LOCAL SCORING
        # ====================================================

        scored = score_papers(
            deduped,
            logger
        )

        round_good = [

            (score, paper)

            for score, paper in scored

            if score >= SCORE_THRESHOLD
        ]

        logger.log(
            f"Accepted papers: "
            f"{len(round_good)}"
        )

        for score, paper in round_good:

            key = (
                paper["title"]
                .lower()
                .strip()
            )

            already_exists = any(

                p["title"]
                .lower()
                .strip() == key

                for _, p in good_papers
            )

            if not already_exists:

                good_papers.append(
                    (score, paper)
                )

                logger.log(
                    f"[KEPT {score}/10] "
                    f"{paper['title']}"
                )

        # ====================================================
        # SORT PAPERS
        # ====================================================

        good_papers.sort(
            key=lambda x: x[0],
            reverse=True
        )

        # ====================================================
        # EARLY TERMINATION
        # ====================================================

        if len(good_papers) >= TARGET_PAPERS:

            logger.log(
                "Target paper count reached."
            )

            break

        attempt += 1

        if attempt > MAX_RETRIES:

            logger.log(
                "Maximum retries reached."
            )

            break

        # ====================================================
        # RETRY QUERY GENERATION
        # ====================================================

        current_queries = generate_retry_queries(

            topic=topic,

            previous_queries=all_queries,

            attempt=attempt,

            logger=logger
        )

    # ========================================================
    # FINAL OUTPUT
    # ========================================================

    final_papers = [

        paper

        for _, paper in good_papers[:TARGET_PAPERS]
    ]

    logger.save_json(
        "retrieved_papers.json",
        final_papers
    )

    logger.log(
        f"Final accepted papers: "
        f"{len(final_papers)}"
    )

    logger.log("=" * 60)

    logger.log("AGENT 1 COMPLETED")

    logger.log("=" * 60)

    return final_papers