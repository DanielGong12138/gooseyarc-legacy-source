# 历史版本第三方组件版权与许可证声明 / Third-party notices for historical releases

发布日期：2026-12-13（UTC）。Published 13 December 2026 (UTC).

## 适用范围 / Scope

本声明适用于下列已停止分发的历史版本。这些版本当时随附的版权和许可证声明**不完整**，现补充如下。
These notices apply to the following discontinued releases, whose bundled notices were **incomplete** at the time.

| 产品 / Product | 平台 / Platform | 版本 / Versions |
|---|---|---|
| 灵魂金 1.9 鹅改（"鹅版"）电脑版 | Windows | 2026-11-14 至 11-19 发布的标准版、永久 Mega 版、私货版（手柄版），以及"灵魂金鹅改私货版 1.0" |
| 鹅改GBA集合 / 鹅改 GOOSE BOY | 安卓（cn.goose.gba） | 2026-11-21 至 11-28 发布的各版本（含 3.0–3.3.3） |
| 鹅改GBA集合 / 鹅改 GOOSE BOY | 网页、Windows、iOS | 同期各版本 |
| GOOSE BOY | 安卓（cn.goose.boy） | 1.0、1.3、1.3.1、1.3.2、1.3.3、1.4 |
| GOOSE BOY | iOS | 1.0 |

---

## 1. mGBA

- **Copyright** © 2013– Jeffrey Pfau and mGBA contributors（各源文件头标注的年份不同 / years vary per file）
- **Licence**：Mozilla Public License 2.0（`LICENSES/MPL-2.0.txt`，https://mozilla.org/MPL/2.0/）
- **Upstream**：https://mgba.io/ · https://github.com/mgba-emu/mgba（版本 / version 0.10.5）
- **在历史版本中的用途 / Use**：GB / GBC / GBA 模拟器核心。安卓版为 libretro 核心库；网页、Windows、iOS 版为 WebAssembly 内核；鹅版为桌面版 mGBA。
- **修改 / Modifications**：均为**修改过的** mGBA 0.10.5。修改内容：扩展卡带和内存映射、存档相关调整、金手指格式、存档类型选择、被动的修改器能力寄存器（不含任何校验逻辑）。完整内容见 `PATCHES/` 和 `VERSION_MAPPING/`。
- **源码 / Source**：https://goose-gba.xyz/legacy-source/ （本仓库的公开副本 / public copy of this repository；镜像地址见 https://goose-gba.xyz/source.html / mirrors listed there）。无法提供的部分见 `KNOWN_LIMITATIONS/`。

mGBA 中包含的第三方组件 / Bundled in mGBA：

| 组件 / Component | 版权 / Copyright | 许可证 / Licence |
|---|---|---|
| blip_buf | Copyright © 2003–2009 Shay Green | LGPL-2.1-or-later（`LICENSES/LGPL-2.1.txt`）；源码随 mGBA 源码一并提供 / source included |
| inih | Copyright © 2009 Ben Hoyt | BSD-3-Clause（`LICENSES/inih-BSD-3-Clause.txt`） |
| libretro API 头文件 libretro.h | Copyright © 2010–2020 The RetroArch team | MIT（`LICENSES/libretro-MIT.txt`）。另编入安卓版桥接库 libsgplay / also compiled into libsgplay |

## 2. 画面滤镜（着色器）/ Display filters (shaders)

下列历史版本的"画面滤镜"功能内置了一张 83 个着色器的表，其中包含下列第三方作品：

- 鹅改安卓、网页、Windows、iOS 各版本；
- GOOSE BOY 1.0–1.4。

**当时删去了原作者的版权和许可证声明，这是我们的错误。** 现补登如下。
**The original authors' copyright and licence notices were removed at the time. That was our mistake.** They are restored below.

| 着色器（应用内名称）/ Shader (in-app name) | 原作者 / 来源 · Author / origin | 许可证 / Licence |
|---|---|---|
| 悠GBA · CRT、悠GBA · LCD | Filippo Scognamiglio，LibretroDroid（https://github.com/Swordfish90/LibretroDroid） | GPL-3.0-or-later（`LICENSES/GPL-3.0.txt`） |
| 2xbr、4xbr | Hyllian / Jararaca（xBR），Copyright © 2011 | GPL-2.0-or-later（`LICENSES/GPL-2.0.txt`） |
| sabr、sabr-lq、Pro · 2xBRz、Pro · 4xBRz、Pro · 4xsbr | Joshua Street（SABR v3.0），部分取自 Hyllian 5xBR v3.7c | GPL-2.0-or-later（`LICENSES/GPL-2.0.txt`） |
| 2xbrm、Pro · 4xBRm、Pro · 8xBRm | 基于 Hyllian xBR 着色器（Copyright © 2011–2015 Hyllian）的 xBR-m 改写版，改写者未署名 / based on Hyllian's xBR (© 2011–2015 Hyllian); adapter not credited | MIT（`LICENSES/MIT.txt`） |
| GoGBA · crt、GoGBA · lcd | Dominus Iniquitatis（mGBA 0.10.5 亦收录 / also shipped with mGBA 0.10.5） | MIT（`LICENSES/MIT.txt`） |
| GoGBA · hq2x | Lior Halphon（SameBoy HQ2x） | MIT（`LICENSES/MIT.txt`） |
| custom_lcd、lcd3x、lcd4x 及组合 / and combinations | Gigaherz | 公有领域 / Public domain |
| scanlines 系列、dot 系列 / scanlines, dot | Themaister | 公有领域 / Public domain |
| gba-color 系列 / gba-color | Pokefan531、hunterk | 公有领域 / Public domain |

- 另有 **40 个着色器来源和授权无法确认**。我们不能为它们写出作者或许可证，因此不在此列出名称。含有它们的版本已经停止分发。
  A further **40 shaders have an origin and licence that cannot be determined**. We cannot name their authors or licences, so they are not listed. The releases containing them are no longer distributed.
- 上述着色器所在的桥接库和网页文件暂不公开源码，见 `KNOWN_LIMITATIONS/` 第 4 项。如果你是这些作品的作者或权利人，请与我们联系。
  The source of the files containing these shaders is not published for now (`KNOWN_LIMITATIONS/` item 4). If you are an author or rights holder of any of these works, please contact us.

## 3. 鹅版电脑版附带的运行库 / Runtime libraries of the Windows desktop edition

手柄版使用的组件包括 Qt 5、glib、libiconv、gettext、graphite2、freetype、harfbuzz、ICU、libpng、libjpeg-turbo、zlib、zstd、brotli、bzip2、pcre2、SDL2、SDL_GameControllerDB 等。

- 当时已随包附上各自的许可证原文。
- 对应源码 / Corresponding source：
  - Qt 5.15：https://invent.kde.org/qt/qt/qtbase/-/tree/fbed962c3195ab3952fa54d40e012ad1a4fdc42b
  - MSYS2 构建配方 / build recipes：https://github.com/msys2/MINGW-packages
  - 精确版本和 SHA-256 / exact versions and SHA-256：`BUILD_INSTRUCTIONS/windows-build-scripts/gamepad_msys2-dependencies-sources-sha256.json`
- 单独发布的 `mGBA_私货手柄版.zip`、`灵魂金鹅改私货版1.0.zip` 当时没有附源码获取说明，现以本声明补正。
  The separately published zips did not include a source offer at the time; this notice corrects that.

标准版、永久 Mega 版使用的 SDL2（zlib 许可证）和 MinGW 运行库（libwinpthread），当时已随附许可证。

## 4. 鹅改 Windows 版附带的组件 / Components of the 鹅改 Windows edition

| 组件 / Component | 版权 / Copyright | 许可证 / Licence |
|---|---|---|
| Microsoft Edge WebView2 SDK 1.0.4370.26（Microsoft.Web.WebView2.Core.dll、Microsoft.Web.WebView2.WinForms.dll、WebView2Loader.dll） | Copyright © Microsoft Corporation | BSD-3-Clause 式许可，原文见 `LICENSES/Microsoft-WebView2-SDK-1.0.4370.26-LICENSE.txt`；SDK 自带的第三方声明见 `…-NOTICE.txt` |

## 5. 网页版运行时 / Web runtime

网页、Windows、iOS 版的 WebAssembly 内核由 Emscripten 3.1.69 编译，其中含有 Emscripten 运行时和 musl libc 的部分代码：

- Emscripten：MIT / University of Illinois/NCSA 双许可，https://github.com/emscripten-core/emscripten/blob/3.1.69/LICENSE
- musl libc：MIT，https://git.musl-libc.org/cgit/musl/tree/COPYRIGHT

## 联系 / Contact

**g07849090920@gmail.com**
