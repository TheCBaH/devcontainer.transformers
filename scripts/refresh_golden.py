"""Rewrite fixtures/golden/<model>.json from a fresh eager run and re-pin its hash in model-candidates.yaml.

Run after a torch/transformers bump, on the architecture the fixture declares:
    uv run --frozen python scripts/refresh_golden.py wav2vec2-base
"""
import json
import sys
import tempfile
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from hf_pt2_tools import exporting  # noqa: E402
from hf_pt2_tools.artifacts import file_hash, write_json  # noqa: E402
from hf_pt2_tools.fixtures import tensor_digest  # noqa: E402


def main(name):
    entry = next(e for e in exporting.read_manifest(ROOT)['models'] if e['id'] == name)
    path = ROOT / entry['golden_outputs']['path']
    old = json.loads(path.read_text())
    captured = {}

    def capture(root, entry, row, inputs, actual):
        captured.update(row=row, inputs=inputs, actual=actual)
        return actual

    exporting.reference_outputs = capture
    with tempfile.TemporaryDirectory() as output:
        exporting.run(ROOT, name, output)
    row = captured['row']
    cases = []
    for observed_inputs, observed in zip(captured['inputs'], captured['actual'], strict=True):
        tensors = dict(zip(entry['output_fields'], observed, strict=True))
        cases.append({'inputs_sha256': tensor_digest(observed_inputs), 'outputs_sha256': tensor_digest(tensors),
                      'outputs': {key: {'dtype': str(value.dtype).removeprefix('torch.'), 'shape': list(value.shape),
                                        'values': value.detach().cpu().reshape(-1).tolist()}
                                  for key, value in tensors.items()}})
    document = {**old, 'architecture': row['producer']['architecture'], 'artifact_id': row['artifact_id'],
                'config_sha256': row['config_sha256'], 'recipe_sha256': row['recipe_sha256'],
                'versions': {key: row['producer']['versions'][key] for key in old['versions']},
                'weight_source': row['weights'], 'cases': cases}
    write_json(path, document)
    manifest = ROOT / 'model-candidates.yaml'
    manifest.write_text(manifest.read_text().replace(entry['golden_outputs']['sha256'], file_hash(path)))


if __name__ == '__main__':
    torch.set_num_threads(1)
    main(sys.argv[1])
