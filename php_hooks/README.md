# PHP Defensive Correlation Hooks

Recommended server-side logging fields:
- request_id (UUID)
- honeypot_triggered (bool)
- csrf_valid (bool)
- rate_limit_bucket
- waf_action
- environment

These should correlate with telemetry.json timestamps.
