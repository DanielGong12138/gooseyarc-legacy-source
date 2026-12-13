# 历史版本与对应源码 / Version mapping

括号内为发行文件中核心库 SHA-256 的前 8 位（arm64-v8a）。
SHA-256 prefixes (first 8 hex digits, arm64-v8a) of the shipped core libraries are given in parentheses.

## 安卓 libretro 核心 / Android libretro cores

| 代号 / Id | 发行版本 / Releases | 核心 / Cores | 源码 / Source | 验证 / Verification |
|---|---|---|---|---|
| S1 | 鹅改GBA集合 2026-11-21 离线授权版（A-1121） | rocket (bfb2b63c) | `Android/S1-A1121-rocket/mgba-0.10.5-goose-rocket-1121.tar.gz`; `PATCHES/S1-rocket-1121_vs_mgba-0.10.5.patch` | 4 个 ABI 重编，仅 build-id 不同（2026-12-01） / 4 ABIs rebuilt, build-id only |
| S2 | 鹅改安卓 3.0–3.1（versionCode 26–29）；A-1121 中的 sg 核心 | rocket (f7c072b2)、sg (1924301f)、independent (e4775510) | `Android/S2-precheats/` | 12 个库重编，仅 build-id 不同（2026-12-01） / 12 libraries rebuilt, build-id only |
| S3 | 鹅改安卓 3.2–3.2.4（versionCode 30–34）；GOOSE BOY 1.0–1.2 | rocket (51443172)、sg (62baa524)、independent (b69ed750) | `Android/S3-cheats/`（rocket、sg）；independent 与 S4 相同，见 `Android/S4-savetype/mgba-0.10.5-goose-independent.tar.gz` | 重编，仅 build-id 不同（2026-11-29） / rebuilt, build-id only |
| S4 | 鹅改安卓 3.3–3.3.3（versionCode 35–38）；GOOSE BOY 1.3、1.3.1、1.3.2、1.3.3、1.4（versionCode 17–24） | rocket (a8885fa0)、sg (fa93166c)、independent (b69ed750) | `Android/S4-savetype/` | 重编，仅 build-id 不同（2026-11-29） / rebuilt, build-id only |

**修改内容摘要 / Summary of modifications**（详见 `PATCHES/`）：

1. 读取即时存档时同时恢复游戏存档（S1 起）。
2. 被动的"修改器能力寄存器"`gooseEditorCapability`（S2 起；核心中没有任何授权校验逻辑）。
3. sg 核心：64 MiB ROM 映射、512 KiB EWRAM、512 KiB Flash（8 个存储体）、Flash ID 0x5347。
4. independent 核心：扩展 EWRAM 和存档映射（S2 起）。
5. 金手指：每条一个作弊组，支持格式前缀（S3 起）。
6. 存档类型选择 `mgba_savetype`；sg 核心标准 Flash ID 选项 `mgba_flashid`（S4）。

## 网页 WebAssembly 内核 / Web cores

| 代号 / Id | 发行版本 / Releases | 内核 / Cores | 源码 / Source | 验证 / Verification |
|---|---|---|---|---|
| W4 | 鹅改网页版、Windows 版（3.2.3 起）、iOS 3.2.3–3.3.1；GOOSE BOY iOS 1.0 | user (017d6afb)、userbig (20b8161f) | `Web/W4-user-userbig/goose-boy-ios1.0-wasm-user-userbig-source.tar.gz` | 逐字节相同（2026-11-29） / byte-identical |
| W1–W3 | 同上各版本中的 core、rocket、independent 内核 | core (8223cd3d)、rocket (b9b9c1c1)、independent (d7fd610e / 109a023a) | **未提供**：见 KNOWN_LIMITATIONS / **not provided**: see KNOWN_LIMITATIONS | 无法验证 / cannot be verified |

同一个网页、Windows、iOS 版本中可能同时有 W4 和 W1–W3 两类内核，因此本仓库只提供这些版本中的**一部分**对应源码。
A given web / Windows / iOS release may contain both W4 and W1–W3 cores, so only **part** of the corresponding source of those releases is provided here.

## Windows 电脑版 / Windows desktop edition（鹅版）

| 代号 / Id | 发行文件 / Shipped file | 源码 / Source | 验证 / Verification |
|---|---|---|---|
| X1 | mGBA-SoulGold.exe (7cc48734)，标准版、永久 Mega 版，2026-11-14 | `Windows/X1-X3/X1_mGBA-SoulGold_source_exe-7cc48734.no-cinema.tar.gz` | 当时随附的源码副本，**未重编验证** / shipped source copy, **not rebuild-verified** |
| X2 | mGBA-SoulGold-Gamepad.exe (a01fb9a9)，私货版（手柄版），2026-11-15 | `Windows/X1-X3/X2_…a01fb9a9.no-cinema.tar.gz` | 同上 / same |
| X3 | mGBA-SoulGold-Gamepad.exe (14f5f140)，2026-11-19 | `Windows/X1-X3/X3_…14f5f140.no-cinema.tar.gz` | 同上 / same |

X1–X3 的公开包是从当时随附的源码包中**只去掉顶层 `cinema/` 目录**后重新打包的，其余文件原样不变。当时原样包的 SHA-256 如下：

- X1：dc59f449414cfb1ea98e0c43a32f75806e0618db616b4ae82ae4f5af65072914
- X2：f2c344436723f901f021af7f2107278a6d8001029fcbd9275e4f868ec191e884
- X3：7ca31a2fb0954d9e3e7fe2da527cb76078d50cfbe9c4bfb8d5d8f9dfa72e8dff

X1–X3 packages are the shipped source archives repacked with **only the top-level `cinema/` directory removed**; everything else is unchanged. The SHA-256 of the original archives are listed above.
