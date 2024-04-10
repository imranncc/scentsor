"""Verify or regenerate a complete local report without overwriting source."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import csv
import json
from .evidence import ROOT, render
from .parity import verify
from .viewer import page
from native.compare import compare


def write_bundle(destination):
    out=Path(destination)
    out.mkdir(exist_ok=False)
    data=render()
    (out/'results.json').write_text(data,encoding='utf-8')
    rows=json.loads(data)['challenge']
    with (out/'challenge.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    (out/'instrument.html').write_text(page(json.loads(data))+'\n',encoding='utf-8')


def compare_bundle(folder):
    originals={'results.json':ROOT/'results.json','challenge.csv':ROOT/'challenge.csv',
               'instrument.html':ROOT.parent/'examples/instrument.html'}
    return [name for name,original in originals.items()
            if (Path(folder)/name).read_bytes()!=original.read_bytes()]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid',type=Path,default=ROOT/'grid.csv')
    parser.add_argument('--native',type=Path,default=ROOT.parent/'native/native.csv')
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    with args.native.open(newline='') as f:
        print('Four-state maxima',compare(f))
    with args.grid.open(newline='') as f:
        print('Feedback maxima',verify(f))
    with TemporaryDirectory() as tmp:
        out=args.out or Path(tmp)/'report'
        write_bundle(out)
        different=compare_bundle(out)
        if different:
            raise SystemExit('Review snapshot differences in '+', '.join(different))
    print('Saved-grid report, table and viewer reproduced exactly.')


if __name__=='__main__':
    main()
