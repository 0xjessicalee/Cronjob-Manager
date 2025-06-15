.PHONY: lint next
lint:
	python -m src.cronmgr lint cronjobs/sample.cron
next:
	python -m src.cronmgr next cronjobs/sample.cron 2
