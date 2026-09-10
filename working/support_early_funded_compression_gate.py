"""Run regression gate first, then the fixed eight-seed 24-event extension."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import early_funded_compressed as compressed

HERE = Path(__file__).resolve().parent


def main():
    # A subprocess isolates the legacy demo's ambient-module source manifest.
    result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', str(HERE),
                             '-p', 'test_early_funded*.py', '-v'], capture_output=True, text=True)
    print(result.stdout, end='', flush=True)
    print(result.stderr, end='', flush=True)
    if result.returncode:
        raise SystemExit(result.returncode)
    output = HERE/'early_funded_compressed_batch'
    output.mkdir(exist_ok=False)
    results = []
    for seed in range(8):
        record = compressed.sample(output/f'seed-{seed}', seed, max_events=24)
        results.append(record)
        print(f'Seed {seed}: {record["reason"]}, {record["events"]} events, '
              f'{record["represented_terms"]} represented terms, {record["circuit_json_bytes"]} circuit bytes.', flush=True)
    certificate = dict(status='Exact compressed-backend regression gate passed; bounded same-seed extension completed',
        tests_passed=True, regression_output=result.stdout+result.stderr,
        seeds=list(range(8)), max_events=24, results=results,
        counts={reason: sum(r['reason'] == reason for r in results) for reason in ('contact', 'event_limit')},
        all_runs_retained=True, source_sha256=dict(compressed.manifest(), **{
            f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                'test_early_funded_compressed.py', 'support_early_funded_compression_gate.py')}),
        limitations=['Specialized to the fixed two-component input, linear native charge maps, positive roots and one-shot law.',
                     'Full decoded-state equality is checked on bounded fixtures; the companion report gives the structural argument.',
                     'Circuit descriptor hashes are representation-specific, not canonical quantum-state invariants.',
                     'Event-limit stops remain censored. Eight seeds do not establish an asymptotic contact rate or mean.'])
    with (output/'summary.json').open('x', encoding='utf-8') as stream:
        json.dump(certificate, stream, indent=2)
        stream.write('\n')
    print(json.dumps(certificate['counts']), flush=True)


if __name__ == '__main__':
    main()
