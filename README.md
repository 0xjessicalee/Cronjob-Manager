# Cronjob Manager

A small CLI to define, simulate, and lint cron entries without needing a system crontab.

## Usage

- Preview crontab entries:
  `python -m src.cronmgr next cronjobs/sample.cron 3`
- Lint crontab syntax:
  `python -m src.cronmgr lint cronjobs/sample.cron`
- Preview YAML jobs:
  `python -m src.cronmgr next-yaml cronjobs/sample.yaml 2`
