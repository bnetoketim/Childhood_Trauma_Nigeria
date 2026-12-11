#!/usr/bin/env python3
"""Compare two complete local figure runs; no participant values are printed."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops
from reproduce_figures_local import SPECS
from verify_figure_inputs_local import verify_integrity


def compare(previous, current):
    for run in (previous, current):
        verify_integrity(run)
    old, new = [json.loads((run/'figure_render_report.json').read_text()) for run in (previous,current)]
    if new.get('input_mode') != 'fresh':
        raise RuntimeError('Current figure run is not explicitly marked fresh')
    results = {}
    for key, spec in SPECS.items():
        a, b = old['figures'][key], new['figures'][key]
        if a['reference_png_sha256'] != b['reference_png_sha256']:
            raise RuntimeError(f'{key}: approved reference changed')
        if a['render_script_sha256'] != b['render_script_sha256']:
            raise RuntimeError(f'{key}: rendering source changed; review required')
        stem = spec[6]
        with Image.open(previous/key/(stem+'.png')) as im1, Image.open(current/key/(stem+'.png')) as im2:
            im1, im2 = im1.convert('RGB'), im2.convert('RGB')
            same = im1.size == im2.size and ImageChops.difference(im1, im2).getbbox() is None
        results[key] = {'decoded_rgb_identical_to_previous_candidate':same,
                        'decoded_rgb_identical_to_approved':b['pixel_identical']}
        print(f'{key}: '+('identical to previous candidate' if same else 'candidate differs; visual review required'))
    return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('previous','current','report'):
        p.add_argument('--'+arg,type=Path,required=True)
    a=p.parse_args()
    if a.report.exists(): p.error('Use a new report path')
    results=compare(a.previous,a.current)
    with a.report.open('x') as f: json.dump(results,f,indent=2); f.write('\n')
    print(f"{sum(x['decoded_rgb_identical_to_previous_candidate'] for x in results.values())}/9 decoded PNG comparisons match the previous candidates exactly.")

if __name__=='__main__':main()
