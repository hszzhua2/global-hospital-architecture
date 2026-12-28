"""Validate the linked CSV tables and rebuild the offline editions. Python >= 3.10."""
from collections import Counter
import csv
from pathlib import Path
import re
import json
import sqlite3
from urllib.parse import urlsplit

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / 'dist'
DATA = BASE / 'data'
NAMES = ('projects', 'design', 'governance', 'facilities', 'operations', 'media', 'sources', 'equipment_schedule')
INT = ('year', 'beds', 'file_size', 'width', 'height', 'page', 'new_qty', 'transfer_qty', 'planned_total')
VALID = {'Africa','Asia','Europe','North America','South America','Oceania'}

def read(name):
    with (DATA / (name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        rows = list(csv.DictReader(f))
    assert rows, name
    for i, row in enumerate(rows, 2):
        assert None not in row and None not in row.values(), (name,i)
        for col, v in row.items():
            if v == '':
                row[col] = None
            elif col.endswith('_url'):
                u = urlsplit(v)
                assert u.scheme in ('http','https') and u.hostname and not u.username, (name,i,col)
            elif col in INT:
                row[col] = int(v)
                assert row[col] >= (0 if col in ('new_qty', 'transfer_qty', 'planned_total') else 1)
            elif col in ('value','floor_area_m2') and re.fullmatch(r'\d+(?:\.\d+)?', v):
                row[col] = float(v) if '.' in v else int(v)
            else:
                assert not re.match(r'^[=+@\t\r]',v), (name,i,col,v)
    return rows

def open_packages(media):
    # Each released original must have matching credits and a downloadable pack.
    images = {row['public_path']: row for row in media if row['download_status'] == 'open'}
    assert len(images) == sum(row['download_status'] == 'open' for row in media)
    def load_index(name):
        with (BASE / 'open_media' / name).open(encoding='utf-8-sig', newline='') as file:
            rows = list(csv.DictReader(file))
        index = {row['public_path']: row for row in rows}
        assert len(index) == len(rows) and index.keys() == images.keys(), name
        return index
    packages = load_index('PACKAGES.csv')
    credits = load_index('ATTRIBUTION.csv')
    links = {}
    for path, row in images.items():
        assert packages[path]['project_id'] == row['project_id']
        for field in ('project_id', 'credit', 'license', 'license_url', 'source_url', 'sha256', 'file_size', 'width', 'height'):
            assert credits[path][field] == str(row[field]), (path, field)
        url = packages[path]['package_url']
        assert url.startswith('https://github.com/hszzhua2/global-hospital-architecture/releases/download/') and url.endswith('.zip')
        links[path] = url
    return links


def validate(db):
    projects=db['projects']
    ids={p['project_id'] for p in projects}
    assert len(ids)==len(projects)
    assert len({(p['iso2'],p['city'],p['project_name']) for p in projects})==len(ids)
    groups={}
    for p in projects:
        key=p['project_id']
        assert re.fullmatch('[A-Z]{2}-[A-F0-9]{8}',key) and key[:2]==p['iso2']
        assert p['continent'] in VALID and p['scope'] in ('hospital','phase'),key
        assert groups.setdefault(p['iso2'],p['continent'])==p['continent']
        assert p['year_type'] in (None,'completed','opened','project_year','established')
        assert bool(p['year'])==bool(p['year_type'])
        assert not p['year'] or 1500<=p['year']<=2100
        assert p['floor_area_m2'] is None or p['floor_area_m2']>0
        assert all(p[x] for x in ('project_name','project_name_zh','city','source_url','design_summary_zh'))
    links={(s['project_id'],s['source_url']) for s in db['sources']}
    assert len(links)==len(db['sources'])
    for p in projects:
        for col in ('source_url','secondary_url'):
            if p[col]:
                assert (p['project_id'],p[col]) in links
    for name,rows in db.items():
        assert len({tuple(r.values()) for r in rows})==len(rows), name
        for row in rows:
            pid=row['project_id']
            assert pid in ids and (pid,row['source_url']) in links, (name,pid)
            if 'value' in row:
                assert row['field'] in labels and row['value'] is not None,(name,pid)
            if name=='media':
                assert row['media_url'] and row['media_type'] in labels
                assert row['basis'] in ('editorial','url_metadata')
                assert row['download_status'] in ('open', 'local_only', 'link_only')
                if row['download_status'] == 'open':
                    assert all(row[k] for k in ('credit', 'license', 'license_url', 'public_path'))
                    assert row['public_path'].startswith('open_media/' + pid + '/')
                else:
                    assert not row['public_path']
                if row['download_status'] != 'link_only':
                    assert row['file_size'] and re.fullmatch('[0-9a-f]{64}', row['sha256'])
                    assert row['archive_path'].startswith('医院资料/' + pid + '_')
                    assert '..' not in Path(row['archive_path']).parts
                else:
                    assert not row['archive_path'] and not row['sha256']
            if name == 'equipment_schedule' and row['new_qty'] is not None:
                assert row['new_qty'] + row['transfer_qty'] == row['planned_total']
    assert len({(r['project_id'],r['period'],r['item_code']) for r in db['equipment_schedule']}) == len(db['equipment_schedule'])
    print('Validated',len(ids),'projects in',len(groups),'country/area codes')

def to_sqlite(db):
    file=OUT/'hospitals.sqlite'
    if file.exists():
        file.unlink()
    con=sqlite3.connect(file)
    con.execute('PRAGMA foreign_keys=ON')
    for name,rows in db.items():
        cols=list(rows[0])
        sql=[]
        for c in cols:
            typ='INTEGER' if c in INT else 'REAL' if c=='floor_area_m2' else 'BLOB' if c=='value' else 'TEXT'
            if c=='project_id':
                typ += ' PRIMARY KEY' if name=='projects' else ' NOT NULL REFERENCES projects(project_id)'
            sql.append(f'"{c}" {typ}')
        con.execute('CREATE TABLE '+name+' ('+', '.join(sql)+')')
        con.executemany('INSERT INTO '+name+' VALUES ('+','.join('?' for _ in cols)+')',
                        [list(r.values()) for r in rows])
        if name!='projects':
            con.execute(f'CREATE INDEX idx_{name}_project ON {name}(project_id)')
    con.execute('CREATE TABLE labels (field TEXT PRIMARY KEY, name_zh TEXT)')
    con.executemany('INSERT INTO labels VALUES (?,?)',labels.items())
    assert not con.execute('PRAGMA foreign_key_check').fetchall()
    assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
    con.commit()
    con.close()

def floor_keys(value):
    """Expand storey labels and inclusive numeric F ranges, as in atlas.html."""
    import unicodedata
    for part in re.split('[,，、]', value or ''):
        key=unicodedata.normalize('NFKC',part).strip().upper()
        key=re.sub(r'^(B\d+)F$',r'\1',key)
        key=re.sub(r'^(\d+)[楼层]$',r'\1F',key)
        match=re.fullmatch(r'(\d{1,2})F?[-–—](\d{1,2})F',key)
        if match and int(match[1])<=int(match[2]):
            for n in range(int(match[1]),int(match[2])+1):
                yield str(n)+'F'
        elif key:
            yield key


def export_floors(projects, media):
    """One row per media record and storey. Retain the original drawing."""
    titles={p['project_id']:p['project_name_zh'] for p in projects}
    columns=['project_id','project_name_zh','level','floor','media_type','label',
             'period','page','notes_zh','download_status','archive_path','sha256','source_url','media_url']
    rows=[]
    for m in media:
        if m['media_type'] not in ('plan','section','elevation','detail','equipment_layout','drawing','wayfinding','directory'):
            continue
        for level in dict.fromkeys(floor_keys(m['floor'])):
            rows.append(dict(m,level=level,project_name_zh=titles[m['project_id']]))
    def order(r):
        v=r['level']
        n=(-int(v[1:]) if re.fullmatch(r'B\d+',v) else int(v[:-1]) if re.fullmatch(r'\d+F',v)
           else 0 if v=='G' else 10000)
        return r['project_id'],n,v,r['media_type'],r['label']
    with (OUT/'floor_index.csv').open('w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=columns,extrasaction='ignore',lineterminator='\n')
        writer.writeheader()
        writer.writerows(sorted(rows,key=order))


def plan_reviews(projects):
    """Join the latest dated plan review for each project without merging phases."""
    reviews = {}
    files = []
    for path in (BASE / 'docs').glob('v*-*.csv'):
        match = re.fullmatch(r'v(\d+(?:\.\d+)+)-\d+\.csv', path.name)
        if match:
            files.append((tuple(map(int, match[1].split('.'))), path))
    for version, path in sorted(files):
        with path.open(encoding='utf-8-sig', newline='') as stream:
            for row in csv.DictReader(stream):
                if not row.get('核查结果与缺项'):
                    continue
                pid = row['项目编号']
                assert pid in projects, (path, pid)
                reviews[pid] = dict(
                    review_version='v' + '.'.join(map(str, version)),
                    review_note_zh=row['核查结果与缺项'],
                    review_url=row['核查来源'],
                )
    return reviews


def export(db):
    OUT.mkdir(exist_ok=True)
    by_id={r['project_id']:dict(r,**{n:[] for n in NAMES[1:]}) for r in db['projects']}
    for n in NAMES[1:]:
        for row in db[n]:
            by_id[row['project_id']][n].append({k:v for k,v in row.items() if k!='project_id'})
    with (OUT/'hospitals.jsonl').open('w',encoding='utf8',newline='\n') as f:
        for p in by_id.values():
            f.write(json.dumps(p,ensure_ascii=False,separators=(',',':'))+'\n')
    to_sqlite(db)
    export_floors(db['projects'],db['media'])
    template=(BASE/'tools'/'atlas.html').read_text(encoding='utf8')
    assert template.count('__ATLAS_DATA__')==1
    reviews = plan_reviews(by_id)
    data=json.dumps({**db,'labels':labels,'packs':open_packages(db['media']),'reviews':reviews},ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    (OUT/'atlas.html').write_text(template.replace('__ATLAS_DATA__',data),encoding='utf8',newline='\n')
    metrics={n:dict(rows=len(rows),projects=len({r['project_id'] for r in rows})) for n,rows in db.items()}
    metrics['codes']=len({r['iso2'] for r in db['projects']})
    metrics['media_types']=dict(Counter(r['media_type'] for r in db['media']))
    media=db['media']
    def coverage(items):
        return {'records':len(items), 'projects':len({x['project_id'] for x in items}),
                'unique_files':len({x['sha256'] for x in items if x['sha256']})}
    metrics['files']={status:coverage([r for r in media if r['download_status']==status])
                      for status in ('open','local_only','link_only')}
    metrics['files']['all_local']=coverage([r for r in media if r['archive_path']])
    metrics['files_by_type']={t:coverage([r for r in media if r['archive_path'] and r['media_type']==t])
                              for t in sorted(metrics['media_types'])}
    metrics['link_checks']=dict(Counter(r['link_check'] for r in db['sources']))
    metrics['columns']={k:sum(r[k] is not None for r in db['projects']) for k in ('architect_firm','year','beds','floor_area_m2')}
    metrics['geography']={c:{'projects':sum(p['continent']==c for p in db['projects']),
         'codes':len({p['iso2'] for p in db['projects'] if p['continent']==c})} for c in sorted(VALID)}
    comparison=[]
    for project in db['projects']:
        pid=project['project_id']
        row={k:project[k] for k in ('project_id','iso2','project_name_zh','project_name')}
        ms=[r for r in db['media'] if r['project_id']==pid]
        row['media_records']=len(ms)
        row['file_count']=len({r['sha256'] for r in ms if r['sha256']})
        row['open_photos']=sum(r['download_status']=='open' for r in ms)
        for t in ('plan','elevation','section','render','photo','site_plan','wayfinding'):
            group=[r for r in ms if r['media_type']==t]
            row[t+'_refs']=len(group)
            row[t+'_files']=len({r['sha256'] for r in group if r['sha256']})
        for t in ('plan','wayfinding'):
            row[t+'_levels']=' | '.join(sorted({r['floor'] for r in ms if r['media_type']==t and r['floor'] and r['sha256']}))
        for t in ('facilities','operations','equipment_schedule'):
            row[t+'_rows']=sum(r['project_id']==pid for r in db[t])
        row.update(review_version='', review_note_zh='', review_url='')
        row.update(reviews.get(pid, {}))
        comparison.append(row)
    with (OUT/'project_coverage.csv').open('w', encoding='utf-8-sig',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(comparison[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(comparison)
    (OUT/'coverage.json').write_text(json.dumps(metrics,indent=2)+'\n',encoding='utf8',newline='\n')
    print('Built dist/atlas.html, dist/hospitals.jsonl, dist/hospitals.sqlite, dist/coverage.json')

if __name__=='__main__':
    labels=json.loads((DATA/'labels.json').read_text(encoding='utf8'))
    db={n:read(n) for n in NAMES}
    validate(db)
    export(db)
