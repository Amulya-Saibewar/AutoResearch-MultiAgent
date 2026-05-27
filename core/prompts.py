# ============================================================
# INITIAL QUERY GENERATION
# ============================================================

def initial_query_prompt(topic):

    return f"""
Generate 3 concise arXiv search queries for:

{topic}

Focus on:
- scaling laws
- model size
- NLP benchmarks
- parameter efficiency

Return ONLY JSON array.
"""


# ============================================================
# RETRY QUERY GENERATION
# ============================================================

def retry_query_prompt(
    topic,
    rejected_papers,
    previous_queries,
    score_threshold,
    attempt,
    max_retries
):

    previous_query_block = "\n".join(
        previous_queries[-5:]
    )

    return f"""
Generate 2 improved arXiv queries for:

{topic}

Previous queries:
{previous_query_block}

Focus on:
- parameter scaling
- benchmark comparison
- LLM performance

Return ONLY JSON array.
"""