# 构建说明 / Build instructions

## 安卓核心（S1–S4）/ Android cores

每个源码包根目录都有 `BUILD-GOOSE.txt`，写明完整的命令和预期结果。
Each archive contains `BUILD-GOOSE.txt` with the exact commands and expected result.

| 项目 / Item | 值 / Value |
|---|---|
| 工具链 / Toolchain | Android NDK 27.2.12479018，CMake 3.22.1，Ninja |
| ABI | arm64-v8a、armeabi-v7a、x86、x86_64；`ANDROID_PLATFORM=android-26` |
| 目标 / Target | `mgba_libretro`，然后 `llvm-strip --strip-unneeded` |
| CMake 选项 / Options | `-DBUILD_LIBRETRO=ON -DBUILD_QT=OFF -DBUILD_SDL=OFF -DBUILD_GL=OFF -DBUILD_GLES2=OFF -DBUILD_GLES3=OFF -DUSE_DEBUGGERS=OFF -DUSE_FFMPEG=OFF -DUSE_LIBZIP=OFF -DUSE_MINIZIP=OFF -DUSE_SQLITE3=OFF -DUSE_ELF=OFF -DUSE_LZMA=OFF -DBUILD_TEST=OFF -DBUILD_SUITE=OFF -DBUILD_EXAMPLE=OFF -DUSE_PNG=OFF -DBUILD_STATIC=ON -DBUILD_SHARED=OFF -DUSE_DISCORD_RPC=OFF -DCMAKE_BUILD_TYPE=Release` |
| 注意 / Note | 必须在**空的** Git 仓库中构建（`git init`，不提交），或在 Git 仓库之外构建，版本字符串才与发行文件相同。<br>Build in an **empty** git repository (or outside any repository) so that the embedded version string matches. |
| 预期结果 / Expected result | 除 20 字节的 GNU build-id 外，与发行库逐字节相同。<br>Identical to the shipped library except the 20-byte GNU build-id. |

在历史安装包中，从 2026-11-23 起，核心以加密形式存放在 `assets/engine/<ABI>/*.so.bin`，运行时解密。用本源码重新构建得到的就是解密后的库，**不需要**任何密钥，本仓库也不包含任何密钥。
From 2026-11-23 the shipped packages stored the core encrypted. Building from this source yields the decrypted library; no key is needed or included.

## 网页内核（W4）/ Web cores

见 W4 包内的 `BUILD-NOTES.txt` 和 `build_user.py`。

- 使用 WSL 中的 Emscripten 3.1.69；
- 必须在原路径构建（源码的绝对路径会以 `__FILE__` 字符串编进 wasm）；
- 预期结果：逐字节相同。

See `BUILD-NOTES.txt` / `build_user.py` in the W4 archive: Emscripten 3.1.69 under WSL, built at the original paths, byte-identical result.

## Windows 电脑版（X1–X3）/ Windows desktop edition

脚本位于 `windows-build-scripts/`，当时的说明原文也在其中：

| 版本 / Edition | 说明 / Notes | 脚本 / Scripts |
|---|---|---|
| X1，SDL 前端 / SDL frontend | `standard_mGBA_build-notes.txt`：WSL 中的 MinGW GCC 13，SDL2 2.30.12，软件渲染 | `standard_patch_mgba_pc.py`、`standard_build_mgba_pc.py` |
| X2、X3，Qt 前端（手柄版） / Qt frontend (gamepad edition) | `gamepad_open-source-sources-and-build.txt`：MSYS2 中的 Qt 5.15.19+kde+r96-1，动态链接，关闭 LTO 和更新器 | `gamepad_fetch_qt.py`、`gamepad_build_qt.py`、`gamepad_package_runtime.py`；依赖的来源和 SHA-256 见 `gamepad_msys2-dependencies-sources-sha256.json` |

- 脚本中写有当时的本机路径，使用前请调整。Scripts contain the original local paths; adjust them before use.
- X1–X3 尚未通过重新编译验证与 exe 的对应关系。X1–X3 have not been rebuild-verified against the shipped exe files.
