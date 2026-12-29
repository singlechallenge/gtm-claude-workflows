-- GTM Pipeline Health & Weekly Cohort Conversion Analysis
-- Tracks outbound & PLG lead conversion from Clay enrichment to Qualified Demo (SQL)

WITH lead_funnel AS (
    SELECT
        DATE_TRUNC('week', created_at)::DATE AS cohort_week,
        acquisition_channel, -- e.g., 'clay_outbound', 'plg_signup', 'linkedin_inbound'
        lead_id,
        icp_fit_score,
        is_qualified_sql,
        demo_booked_at,
        closed_won_amount,
        EXTRACT(EPOCH FROM (demo_booked_at - created_at)) / 86400.0 AS days_to_demo
    FROM analytics.gtm_leads
    WHERE created_at >= CURRENT_DATE - INTERVAL '90 days'
      AND icp_fit_score >= 7 -- Filter only qualified ICP accounts
)

SELECT
    cohort_week,
    acquisition_channel,
    COUNT(DISTINCT lead_id) AS total_qualified_leads,
    COUNT(DISTINCT CASE WHEN is_qualified_sql THEN lead_id END) AS total_sqls,
    ROUND(
        COUNT(DISTINCT CASE WHEN is_qualified_sql THEN lead_id END)::NUMERIC 
        / NULLIF(COUNT(DISTINCT lead_id), 0) * 100, 
        2
    ) AS lead_to_sql_rate_pct,
    ROUND(AVG(days_to_demo), 1) AS avg_days_to_demo,
    COALESCE(SUM(closed_won_amount), 0) AS cohort_pipeline_revenue
FROM lead_funnel
GROUP BY 1, 2
ORDER BY cohort_week DESC, total_sqls DESC;
