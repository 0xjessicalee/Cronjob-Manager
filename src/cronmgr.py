import sys
import json
from datetime import datetime
from dataclasses import dataclass
from typing import List, Optional

from croniter import croniter

@dataclass
class CronJob:
    name: str
    schedule: str
    command: str

    def next_run(self, base: Optional[datetime] = None) -> datetime:
        base = base or datetime.now()
        it = croniter(self.schedule, base)
        return it.get_next(datetime)


def parse_crontab(lines: List[str]) -> List[CronJob]:
    jobs: List[CronJob] = []
    for idx, raw in enumerate(lines):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) < 6:
            raise ValueError(f"Line {idx+1}: not enough fields")
        schedule = " ".join(parts[:5])
        command = " ".join(parts[5:])
        jobs.append(CronJob(name=f"job_{idx+1}", schedule=schedule, command=command))
    return jobs


def cmd_lint(path: str) -> int:
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    try:
        jobs = parse_crontab(lines)
    except Exception as e:
        print(f"lint error: {e}")
        return 2
    bad: List[str] = []
    for j in jobs:
        try:
            croniter(j.schedule, datetime.now())
        except Exception as e:
            bad.append(f"{j.name}: invalid schedule '{j.schedule}': {e}")
    if bad:
        print("\n".join(bad))
        return 1
    print(f"ok: {len(jobs)} jobs")
    return 0


def cmd_next(path: str, count: int = 3) -> int:
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    jobs = parse_crontab(lines)
    out = {}
    now = datetime.now()
    for j in jobs:
        it = croniter(j.schedule, now)
        out[j.name] = [it.get_next(datetime).isoformat(sep=' ') for _ in range(count)]
    print(json.dumps(out, indent=2))
    return 0


def main(argv: List[str]) -> int:
    from loader import load_yaml
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        print("Usage: python -m src.cronmgr <lint|next|next-yaml> <file> [count]")
        return 0
    cmd = argv[1]
    if cmd == "lint":
        if len(argv) < 3:
            print("error: missing file")
            return 2
        return cmd_lint(argv[2])
    if cmd == "next":
        if len(argv) < 3:
            print("error: missing file")
            return 2
        count = int(argv[3]) if len(argv) > 3 else 3
        return cmd_next(argv[2], count)
    print(f"unknown command: {cmd}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))


    if cmd == 'next-yaml':
        if len(argv) < 3:
            print('error: missing file')
            return 2
        count = int(argv[3]) if len(argv) > 3 else 3
        jobs = load_yaml(argv[2])
        from croniter import croniter
        from datetime import datetime
        import json
        now = datetime.now()
        out = {}
        for j in jobs:
            it = croniter(j.schedule, now)
            out[j.name] = [it.get_next(datetime).isoformat(sep=' ') for _ in range(count)]
        print(json.dumps(out, indent=2))
        return 0
