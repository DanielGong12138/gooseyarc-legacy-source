from pathlib import Path
import subprocess
ROOT=Path('D:/SGInput')
wp=lambda p:'/mnt/'+str(p.absolute())[0].lower()+str(p.absolute())[2:].replace('\\','/')
tools=ROOT/'qt_host_tools';tools.mkdir(exist_ok=True)
wrapper='''#!/usr/bin/env python3
import os,sys,subprocess,pathlib,re
exe=pathlib.Path('/mnt/d/SGInput/deps/qt/mingw64/bin')/NAME

def win(s):
 if s.startswith('/mnt/') and len(s)>7:return s[5].upper()+':/'+s[7:]
 if s.startswith('/') and not s.startswith('//'):return '//wsl.localhost/'+os.environ.get('WSL_DISTRO_NAME','Ubuntu')+s
 return s
args=[]
for a in sys.argv[1:]:
 if a.startswith('-I/') or a.startswith('-F/'):a=a[:2]+win(a[2:])
 elif a.startswith('/'):a=win(a)
 args.append(a)
if exe.name=='rcc.exe':
 for i,a in enumerate(sys.argv[1:]):
  if a.endswith('.qrc'):
   src=pathlib.Path(a);temp=src.with_name(src.stem+'.windows.qrc')
   text=src.read_text(encoding='utf-8');text=re.sub(r'/mnt/([a-z])/',lambda m:m.group(1).upper()+':/',text)
   temp.write_text(text,encoding='utf-8');args[i]=win(str(temp))
r=subprocess.run([str(exe),*args])
flag='-o' if '-o' in sys.argv else '--output' if '--output' in sys.argv else None
if flag:
 p=pathlib.Path(sys.argv[sys.argv.index(flag)+1])
 for q in [p,pathlib.Path(str(p)+'.d')]:
  if q.exists() and q.suffix!='.qm':
   try:
    t=q.read_text(encoding='utf-8');t=re.sub(r'([A-Za-z]):/',lambda m:'/mnt/'+m.group(1).lower()+'/',t);q.write_text(t,encoding='utf-8')
   except UnicodeDecodeError:pass
sys.exit(r.returncode)
'''
for name,exe in [('moc','moc.exe'),('uic','uic.exe'),('rcc','rcc.exe'),('lrelease','lrelease-qt5.exe')]:
 p=tools/name;p.write_bytes(wrapper.replace('/NAME','/'+repr(exe)).encode('utf-8'));p.chmod(0o755)
src=ROOT/'mgba_source';p=src/'src/platform/qt/CMakeLists.txt';text=p.read_text(encoding='utf-8')
needle='set(QT Qt5)';insertion='''
if(SG_QT_HOST_TOOLS)
 foreach(tool moc uic rcc)
  if(TARGET Qt5::${tool})
   set_property(TARGET Qt5::${tool} PROPERTY IMPORTED_LOCATION "${SG_QT_HOST_TOOLS}/${tool}")
  endif()
 endforeach()
endif()
'''
if 'if(SG_QT_HOST_TOOLS)' not in text:
 text=text.replace(needle,needle+insertion)
 text=text.replace('find_package(${QT}LinguistTools)','find_package(${QT}LinguistTools)\nif(SG_QT_HOST_TOOLS AND TARGET Qt5::lrelease)\nset_property(TARGET Qt5::lrelease PROPERTY IMPORTED_LOCATION "${SG_QT_HOST_TOOLS}/lrelease")\nendif()')
 p.write_text(text,encoding='utf-8')
base=Path('D:/SGBase');sdl=base/'pc_deps/SDL2-2.30.12/x86_64-w64-mingw32'
args=['wsl','--exec','cmake','-S',wp(src),'-B',wp(ROOT/'build-portable'),'-G','Ninja','-DCMAKE_POLICY_VERSION_MINIMUM=3.5','-DCMAKE_TOOLCHAIN_FILE='+wp(base/'pc_deps/mingw.cmake'),'-DCMAKE_PREFIX_PATH='+wp(ROOT/'deps/qt/mingw64')+';'+wp(sdl),'-DSG_QT_HOST_TOOLS='+wp(tools),'-DCMAKE_BUILD_TYPE=Release','-DSDL2_INCLUDE_DIRS='+wp(sdl/'include/SDL2'),'-DSDL2_LIBRARIES='+wp(sdl/'lib/libSDL2.dll.a'),'-DSDL2MAIN_LIBRARY='+wp(sdl/'lib/libSDL2main.a')]
opts=dict(BUILD_QT='ON',BUILD_LTO='OFF',BUILD_SDL='ON',BUILD_LIBRETRO='OFF',BUILD_SHARED='OFF',BUILD_STATIC='ON',BUILD_GL='OFF',BUILD_GLES2='OFF',BUILD_GLES3='OFF',M_CORE_GB='OFF',ENABLE_SCRIPTING='OFF',BUILD_UPDATER='OFF',BUILD_QT_MULTIMEDIA='OFF',BUILD_QT_FFMPEG='OFF')
for x in ['FFMPEG','ZLIB','MINIZIP','PNG','LIBZIP','SQLITE3','ELF','LUA','LZMA','DISCORD_RPC','EDITLINE','DEBUGGERS','EPOXY','PIXMAN','GDB_STUB']:opts['USE_'+x]='OFF'
subprocess.run(args+['-D'+k+'='+v for k,v in opts.items()],check=True)
subprocess.run(['wsl','--exec','cmake','--build',wp(ROOT/'build-portable'),'--target','mgba-qt','-j','6'],check=True)
