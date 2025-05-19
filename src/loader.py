from __future__ import annotations
import yaml
from typing import List
from dataclasses import dataclass

@dataclass
class JobDef:
    name: str
    schedule: str
    command: str


def load_yaml(path: str) -> List[JobDef]:
    with open(path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {}
    jobs = []
    for item in data.get('jobs', []):
        jobs.append(JobDef(
            name=item['name'],
            schedule=item['schedule'],
            command=item['command'],
        ))
    return jobs
