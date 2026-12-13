import concurrent.futures,hashlib,json,re,subprocess,tarfile,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent;D=ROOT/'deps';P=json.loads((D/'packages.json').read_text());skip={'python','python-packaging','tcl','tk','ncurses','tzdata','mpdecimal','wineditline'}
needed=[k for k in json.loads((D/'needed.json').read_text()) if k.removeprefix('mingw-w64-x86_64-') not in skip] if hasattr(str,'removeprefix') else [k for k in json.loads((D/'needed.json').read_text()) if k[len('mingw-w64-x86_64-'):] not in skip]
for k,v in P.items():
 if any(x.split('=')[0]=='mingw-w64-x86_64-vulkan' for x in v.get('PROVIDES',[])):needed.append(k)
needed=sorted(set(needed));downloads=D/'downloads';downloads.mkdir(exist_ok=True);prefix=D/'qt';prefix.mkdir(exist_ok=True)
def download(k):
 p=P[k];name=p['FILENAME'][0];dest=downloads/name;expected=p['SHA256SUM'][0]
 if not dest.exists() or hashlib.sha256(dest.read_bytes()).hexdigest()!=expected:
  data=urllib.request.urlopen('https://repo.msys2.org/mingw/mingw64/'+name,timeout=90).read();assert hashlib.sha256(data).hexdigest()==expected;dest.write_bytes(data)
 return k,dest
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 for k,dest in pool.map(download,needed):
  tar=dest.with_suffix('.tar')
  if not tar.exists():
   path=lambda p:'/mnt/'+str(p.resolve())[0].lower()+str(p.resolve())[2:].replace('\\','/')
   subprocess.run(['wsl','--exec','python3',path(D/'unzstd.py'),path(dest),path(tar)],check=True)
  with tarfile.open(tar) as archive:
   for m in archive:
    parts=Path(m.name).parts
    if not parts or parts[0]!='mingw64' or '..' in parts or not m.isfile():continue
    target=prefix.joinpath(*parts);assert str(target.resolve()).startswith(str(prefix.resolve())+'\\');target.parent.mkdir(parents=True,exist_ok=True)
    with archive.extractfile(m) as src,target.open('wb') as out:out.write(src.read())
  print('EXTRACTED',k,flush=True)
(D/'qt_packages_used.json').write_text(json.dumps({k:P[k] for k in needed},indent=2),encoding='utf-8')
print('QT SDK READY',prefix.resolve(),flush=True)
