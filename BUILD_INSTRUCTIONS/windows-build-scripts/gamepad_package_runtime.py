from pathlib import Path
import shutil,json,struct
ROOT=Path(__file__).resolve().parent
DEST=Path(json.loads((ROOT/'named_delivery.json').read_text(encoding='utf-8'))['path'])
OUT=DEST/'mGBA_私货手柄版';OUT.mkdir(exist_ok=True)
SDK=ROOT/'deps/qt/mingw64'
def imports(path):
 data=path.read_bytes();pe=struct.unpack_from('<I',data,60)[0];coff=pe+4
 n=struct.unpack_from('<H',data,coff+2)[0];size=struct.unpack_from('<H',data,coff+16)[0];opt=coff+20
 dd=opt+(112 if struct.unpack_from('<H',data,opt)[0]==0x20b else 96)
 rva=struct.unpack_from('<I',data,dd+8)[0];secs=[]
 for i in range(n):
  off=opt+size+i*40;vs,va,rs,rp=struct.unpack_from('<IIII',data,off+8);secs.append((va,max(vs,rs),rp))
 def off(r):
  for va,sz,p in secs:
   if va<=r<va+sz:return p+r-va
  raise ValueError((path,r))
 if not rva:return []
 pos=off(rva);out=[]
 while any(data[pos:pos+20]):
  name=off(struct.unpack_from('<I',data,pos+12)[0]);out.append(data[name:data.index(b'\0',name)].decode('ascii'));pos+=20
 return out
def package():
 exe=ROOT/'build-portable/qt/mgba.exe'
 if not exe.exists():
  candidates=list((ROOT/'build-portable').rglob('mgba.exe'))+list((ROOT/'build-portable').rglob('mgba-qt.exe'))
  assert candidates,'Frontend not built';exe=candidates[0]
 target=OUT/'mGBA-SoulGold-Gamepad.exe';shutil.copy2(exe,target)
 available={p.name.lower():p for p in (SDK/'bin').glob('*.dll')}
 available['sdl2.dll']=ROOT.parent/'worksoulgold19/pc_runtime/SDL2.dll'
 todo=[target];copied=[];system=[]
 plugins=SDK/'share/qt5/plugins'
 for rel in ['platforms/qwindows.dll','styles/qwindowsvistastyle.dll','imageformats/qico.dll','imageformats/qjpeg.dll','imageformats/qgif.dll']:
  p=plugins/rel
  if p.exists():
   dest=OUT/'plugins'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest);todo.append(dest)
 seen=set()
 while todo:
  path=todo.pop()
  for name in imports(path):
   name=name.lower()
   if name in seen:continue
   seen.add(name)
   if name in available:
    dest=OUT/available[name].name;shutil.copy2(available[name],dest);todo.append(dest);copied.append(dest.name)
   else:system.append(name)
 (OUT/'qt.conf').write_text('[Paths]\nPlugins=plugins\nTranslations=translations\n',encoding='utf-8')
 (OUT/'portable.ini').touch()
 (OUT/'qt.ini').write_text('[General]\nlanguage=zh_CN\n',encoding='utf-8')
 trans=OUT/'translations';trans.mkdir(exist_ok=True)
 for p in (SDK/'share/qt5/translations').glob('*zh_CN.qm'):shutil.copy2(p,trans/p.name)
 for name in ['gamecontrollerdb.txt','LICENSE']:shutil.copy2(ROOT/'assets'/name,OUT/('SDL_GameControllerDB-LICENSE.txt' if name=='LICENSE' else name))
 shutil.copytree(SDK/'share/licenses',OUT/'licenses',dirs_exist_ok=True)
 shutil.copy2(ROOT/'mgba_source/LICENSE',OUT/'mGBA-MPL-2.0.txt')
 report={'dlls':sorted(copied),'system_imports':sorted(system),'private_frontend':str(target)}
 (ROOT/'runtime_dependencies.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':package()
