{
  "evaluation": {
    "source": {
      "name": "total_revenue_eur",
      "display": "source",
      "aggregation": "MIN"
    },
    "comparison_operator": "LESS_THAN",
    "threshold": {
      "value": {
        "double_value": 40000.0
      }
    },
    "notification": {}
  },
  "schedule": {
    "quartz_cron_schedule": "5 0 0 ? * Sat",
    "timezone_id": "Europe/Madrid"
  },
  "query_lines": [
    "SELECT",
    "  city,",
    "  total_revenue_eur",
    "FROM demo_albego_dev.gold.sessions_by_city_gold",
    "ORDER BY total_revenue_eur ASC"
  ]
}
