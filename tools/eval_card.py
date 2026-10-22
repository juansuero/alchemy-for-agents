#!/usr/bin/env python3
"""Print a case and fixtures for a fresh evaluation session; does not run a model."""
from __future__ import annotations
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('case_id',nargs='?');ap.add_argument('--list',action='store_true');ap.add_argument('--rubric',action='store_true',help='Evaluator only: reveal expected routes/checks')
 args=ap.parse_args()
 cases=[json.loads(x) for x in (ROOT/'evals/cases.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
 if args.list:
  for c in cases:print(c['id'],c['kind'],c['output_language'])
  return
 found=[c for c in cases if c['id']==args.case_id]
 if not found:ap.error('Unknown case ID; use --list.')
 c=found[0]
 print(c['prompt'])
 for file in c['fixtures']:
  print('\n--- Supplied artifact: '+file+' ---\n')
  print((ROOT/'evals/fixtures'/file).read_text(encoding='utf-8'))
 if args.rubric:
  print('\n--- EVALUATOR ONLY: do not paste into the tested session ---')
  print('Expected routes:',c['expected_routes']);print('Output language:',c['output_language'])
  for x in c['checks']:print('-',x)
if __name__=='__main__':main()
