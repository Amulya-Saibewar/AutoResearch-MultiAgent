import arxiv
import time

from core.config import (

    ARXIV_DELAY,

    ARXIV_RETRIES
)

# ============================================================
# FETCH PAPERS FROM ARXIV
# ============================================================

def fetch_arxiv(
    query,
    n,
    exclude_titles=None,
    logger=None
):

    if exclude_titles is None:

        exclude_titles = set()

    # =========================================================
    # CLEAN QUERY
    # =========================================================

    query = (
        query
        .replace('"', '')
        .strip()
    )

    if logger:

        logger.log(
            f"[arXiv] Searching: {query}"
        )

    # =========================================================
    # LIGHTWEIGHT CLIENT
    # =========================================================

    client = arxiv.Client(

        page_size=5,

        delay_seconds=ARXIV_DELAY,

        num_retries=ARXIV_RETRIES
    )

    # =========================================================
    # SEARCH OBJECT
    # =========================================================

    search = arxiv.Search(

        query=query,

        max_results=n,

        sort_by=arxiv.SortCriterion.Relevance
    )

    results = []

    try:

        papers = client.results(search)

        for paper in papers:

            key = (
                paper.title
                .lower()
                .strip()
            )

            # =================================================
            # DEDUPLICATION
            # =================================================

            if key in exclude_titles:
                continue

            results.append({

                "title": paper.title,

                "authors":
                    ", ".join(
                        a.name
                        for a in paper.authors[:3]
                    )
                    + (
                        " et al."
                        if len(paper.authors) > 3
                        else ""
                    ),

                "year": paper.published.year,

                # Smaller abstract = lower memory
                # faster frontend rendering

                "abstract": paper.summary[:500],

                "url": paper.entry_id
            })

            if logger:

                logger.log(
                    f"[arXiv] Retrieved: "
                    f"{paper.title[:60]}"
                )

            # =================================================
            # EARLY STOP
            # =================================================

            if len(results) >= n:
                break

    except Exception as e:

        if logger:

            logger.log(
                f"[arXiv ERROR] {str(e)}"
            )

    # =========================================================
    # POLITE DELAY
    # =========================================================

    time.sleep(ARXIV_DELAY)

    return results