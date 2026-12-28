"""Download or verify the individually licensed Commons originals listed in media.csv."""
import argparse
import csv
import hashlib
from pathlib import Path
import shutil
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
AGENT = 'GlobalHospitalArchitecture/1.2 (https://github.com/hszzhua2/global-hospital-architecture)'


def validate(path, row):
    if path.stat().st_size != int(row['file_size']):
        raise ValueError('unexpected byte size')
    if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
        raise ValueError('SHA-256 mismatch')


def fetch(row, dest, verify):
    name = row['public_path']
    target = (dest / name).resolve()
    if not name.startswith('open_media/' + row['project_id'] + '/') or not target.is_relative_to(dest):
        raise ValueError('invalid target path')
    if target.exists() or verify:
        validate(target, row)
        return
    uri = urlsplit(row['media_url'])
    if uri.scheme != 'https' or uri.netloc != 'upload.wikimedia.org' or not uri.path.startswith('/wikipedia/commons/'):
        raise ValueError('unexpected source')
    target.parent.mkdir(exist_ok=True, parents=True)
    req = Request(row['media_url'], headers={'User-Agent': AGENT})
    with NamedTemporaryFile(dir=target.parent, delete=False) as file:
        tmp = Path(file.name)
    try:
        with urlopen(req, timeout=60) as response, tmp.open('wb') as out:
            out.write(response.read(int(row['file_size']) + 1))
        validate(tmp, row)
        tmp.rename(target)
    finally:
        tmp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='Parent directory for open_media/')
    parser.add_argument('--project', help='A project_id, e.g. JP-66604EFD')
    parser.add_argument('--verify-only', action='store_true', help='Local checks only')
    args = parser.parse_args()
    dest = args.directory.resolve()
    with (ROOT / 'data/media.csv').open(encoding='utf-8-sig', newline='') as stream:
        rows = [r for r in csv.DictReader(stream) if r['download_status'] == 'open'
                and (not args.project or args.project == r['project_id'])]
    if not rows:
        parser.error('No matching open images')
    if not args.verify_only:
        folder = dest / 'open_media'
        folder.mkdir(exist_ok=True, parents=True)
        for name in ['ATTRIBUTION.csv', 'README.md']:
            source = ROOT / 'open_media' / name
            if not (folder / name).exists():
                shutil.copyfile(source, folder / name)
    errors = 0
    for row in rows:
        try:
            if not args.verify_only and not (dest / row['public_path']).exists():
                time.sleep(1)
            fetch(row, dest, args.verify_only)
        except (OSError, ValueError) as exc:
            print(row['public_path'], exc)
            errors += 1
            if isinstance(exc, HTTPError) and exc.code in (429, 503):
                print('Source rate limit. Retry later.')
                return 1
    print(f"Verified {len(rows) - errors}/{len(rows)} images")
    return int(errors > 0)


if __name__ == '__main__':
    raise SystemExit(main())
