import subprocess
from pathlib import Path
from target import ROOT
src='/mnt/d/OneDrive/文档/ChatGPT/自制口袋妖怪改版/worksoulgold19/'
args=['wsl','--exec','cmake','-S',src+'mgba_pc_source','-B','/home/gong/sg19-mgba-win','-G','Ninja',
 '-DSG_QA_BUILD=ON','-DCMAKE_POLICY_VERSION_MINIMUM=3.5','-DCMAKE_TOOLCHAIN_FILE='+src+'pc_deps/mingw.cmake',
 '-DCMAKE_PREFIX_PATH='+src+'pc_deps/SDL2-2.30.12/x86_64-w64-mingw32','-DCMAKE_BUILD_TYPE=Release', '-DSDL2_INCLUDE_DIRS='+src+'pc_deps/SDL2-2.30.12/x86_64-w64-mingw32/include/SDL2', '-DSDL2_LIBRARIES='+src+'pc_deps/SDL2-2.30.12/x86_64-w64-mingw32/lib/libSDL2.dll.a', '-DSDL2MAIN_LIBRARY='+src+'pc_deps/SDL2-2.30.12/x86_64-w64-mingw32/lib/libSDL2main.a']
opts=dict(BUILD_QT='OFF',BUILD_SDL='ON',BUILD_LIBRETRO='ON',BUILD_SHARED='OFF',BUILD_STATIC='ON',BUILD_GL='OFF',BUILD_GLES2='OFF',BUILD_GLES3='OFF',M_CORE_GB='OFF',ENABLE_SCRIPTING='OFF')
for x in ['FFMPEG','ZLIB','MINIZIP','PNG','LIBZIP','SQLITE3','ELF','LUA','LZMA','DISCORD_RPC','EDITLINE','DEBUGGERS','EPOXY','PIXMAN','GDB_STUB']:opts['USE_'+x]='OFF'
subprocess.check_call(args+['-D'+k+'='+v for k,v in opts.items()])
subprocess.check_call(['wsl','--exec','cmake','--build','/home/gong/sg19-mgba-win','-j','6'])
