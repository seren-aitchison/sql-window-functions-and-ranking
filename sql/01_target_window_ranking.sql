SELECT
target_id,
pathway,
evidence_score,
ROW_NUMBER() OVER (ORDER BY evidence_score DESC) AS overall_rank,
ROW_NUMBER() OVER (PARTITION BY pathway ORDER BY evidence_score DESC) AS pathway_rank,
ROUND(PERCENT_RANK() OVER (ORDER BY evidence_score), 3) AS score_percentile
FROM target_scores
ORDER BY overall_rank;
