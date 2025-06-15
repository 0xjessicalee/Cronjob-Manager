from src.cronmgr import parse_crontab

def test_parse_basic():
    lines = [
        "*/10 * * * * echo a",
        "0 0 1 * * /bin/true",
    ]
    jobs = parse_crontab(lines)
    assert len(jobs) == 2
    assert jobs[0].schedule == "*/10 * * * *"
