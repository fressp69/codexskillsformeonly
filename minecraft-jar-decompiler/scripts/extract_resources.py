#!/usr/bin/env python3
import argparse
from pathlib import Path
from common import extract_safe
p=argparse.ArgumentParser(description='Safely extract JAR entries without executing them.')
p.add_argument('jar',type=Path); p.add_argument('destination',type=Path); a=p.parse_args()
try: count=extract_safe(a.jar,a.destination)
except (OSError,ValueError) as e: raise SystemExit(f'Extraction stopped safely: {e}')
print(f'Extracted {count} entries to {a.destination.resolve()}')
