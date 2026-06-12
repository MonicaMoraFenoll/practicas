{
  "evaluation": {
    "source": {
      "name": "pct_fallidas",
      "display": "source",
      "aggregation": "MAX"
    },
    "comparison_operator": "GREATER_THAN",
    "threshold": {
      "value": {
        "double_value": 7.0
      }
    },
    "notification": {
      "notify_on_ok": true
    }
  },
  "schedule": {
    "quartz_cron_schedule": "20 0 0 ? * Sat",
    "timezone_id": "Europe/Madrid"
  },
  "query_lines": [
    "SELECT",
    "  city,",
    "  ROUND(100.0 * SUM(CASE WHEN status <> 'completed' THEN 1 ELSE 0 END) / COUNT(*), 2) AS pct_fallidas",
    "FROM demo_albego_dev.silver.sessions",
    "GROUP BY city",
    "ORDER BY pct_fallidas DESC"
  ]
}
