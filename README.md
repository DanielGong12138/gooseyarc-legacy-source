# GOOSE BOY / 鹅改 历史版本开源组件源码（gooseyarc-legacy-source）

[中文](#中文) · [English](#english)

---

## 中文

### 这是什么

本仓库提供已停止分发的历史版本中所用**修改版 mGBA 0.10.5** 的对应源码、修改补丁、构建说明和第三方许可证声明。整理和公开时间：2026 年 12 月 13 日（UTC）。

涉及的历史产品：

- GOOSE BOY 1.0–1.4（安卓，包名 cn.goose.boy）
- GOOSE BOY iOS 1.0
- 鹅改GBA集合 / 鹅改 GOOSE BOY（安卓 cn.goose.gba、网页版、Windows 版、iOS 版）
- 灵魂金 1.9 鹅改（"鹅版"）Windows 电脑版

**本仓库不提供以下内容**：

- 任何游戏或 ROM；
- 游戏改版资源和 ROM 内置修改器；
- 历史授权码；
- 历史安装包或旧版模拟器下载。

这些历史版本已经全部停止分发和自动更新，本仓库也不会恢复它们的下载。

本仓库与新工程 GooseyArc 的产品源码**相互独立**。GooseyArc 是另行开发的新工程，其源码另行发布。

### 许可证

- 每个文件都保留其**原始许可证**。mGBA 及其修改为 MPL-2.0；blip_buf 为 LGPL-2.1-or-later；inih 为 BSD-3-Clause；libretro.h 为 MIT。详见 [THIRD_PARTY_NOTICES/](THIRD_PARTY_NOTICES/THIRD_PARTY_NOTICES.md) 和 [LICENSES/](LICENSES/)。
- 本仓库**没有**把任何第三方源码重新授权。

### 目录

| 目录 | 内容 |
|---|---|
| `Android/` | 安卓 libretro 核心的对应源码，分为 S1–S4 四组 |
| `Web/` | 网页 WebAssembly 内核 user、userbig 的对应源码（W4） |
| `Windows/` | 鹅版 Windows 电脑版当时随包附带的源码（X1–X3，已去掉上游测试目录 `cinema/`，见已知限制） |
| `PATCHES/` | 相对官方 mGBA 0.10.5 的修改补丁（exact：逐字节；readable：便于阅读） |
| `BUILD_INSTRUCTIONS/` | 构建方法；Windows 构建脚本 |
| `VERSION_MAPPING/` | 历史版本与源码的对应表，以及验证程度 |
| `KNOWN_LIMITATIONS/` | **无法恢复或未能验证的部分**，请务必阅读 |
| `LICENSES/` | 许可证全文 |
| `THIRD_PARTY_NOTICES/` | 第三方版权与许可证声明，含历史版本画面滤镜原作者 |
| `SHA256SUMS` | 本仓库全部文件的 SHA-256 |

### 验证程度（不同来源的证据强度不同）

| 代号 | 范围 | 验证结果 |
|---|---|---|
| S1–S4 | 安卓核心 | 用本仓库源码重新编译后，与发行时的库**只差 20 字节 GNU build-id**（该字段取决于构建目录），其余逐字节相同 |
| W4 | 网页 user、userbig 内核 | 重新编译后与发行文件**逐字节相同** |
| X1–X3 | Windows 电脑版 | **当时随发行包附带的源码副本**，尚**未**通过重新编译验证与 exe 的对应关系 |

另有若干历史内核和版本**无法提供准确对应的源码**，详见 [KNOWN_LIMITATIONS](KNOWN_LIMITATIONS/KNOWN_LIMITATIONS.md)。本仓库不以"最接近的源码"冒充对应源码。

### 历史版本声明

这些历史版本当时没有附上 mGBA 源码的获取方式，第三方组件和画面滤镜的版权、许可证声明也不完整。这是我们的错误，在此致歉。本仓库用于补正这些问题。

### 联系

源码索取、许可证问题、版权问题（包括第三方作品的作者或权利人），请写信至：**g07849090920@gmail.com**

---

## English

### What this is

This repository provides the corresponding source code, patches, build instructions and third-party notices for the **modified mGBA 0.10.5** used in discontinued historical releases. It was compiled and published on 13 December 2026 (UTC).

Historical products covered:

- GOOSE BOY 1.0–1.4 (Android, cn.goose.boy)
- GOOSE BOY iOS 1.0
- 鹅改GBA集合 / 鹅改 GOOSE BOY (Android cn.goose.gba, web, Windows, iOS)
- 灵魂金 1.9 鹅改 Windows desktop edition

**This repository does not contain:**

- any games or ROMs;
- ROM hacks or in-ROM editor modules;
- historical activation codes;
- historical installers or downloads of the old emulators.

All of these historical releases have been withdrawn from distribution and auto-update, and this repository does not bring them back.

This repository is **separate** from the source of GooseyArc, a newly developed project whose source is published separately.

### Licences

- Every file keeps its **original licence**: mGBA and its modifications are MPL-2.0; blip_buf is LGPL-2.1-or-later; inih is BSD-3-Clause; libretro.h is MIT. See [THIRD_PARTY_NOTICES/](THIRD_PARTY_NOTICES/THIRD_PARTY_NOTICES.md) and [LICENSES/](LICENSES/).
- Nothing in this repository is relicensed.

### Verification levels

| Id | Scope | Result |
|---|---|---|
| S1–S4 | Android cores | Rebuilding from this source gives libraries identical to the shipped ones **except the 20-byte GNU build-id**, which depends on the build directory |
| W4 | Web user / userbig cores | Rebuild is **byte-identical** |
| X1–X3 | Windows desktop edition | **Copies of the source that was shipped with the releases at the time**; correspondence with the exe has **not** been verified by rebuilding |

Some historical cores and versions **cannot be matched to exact corresponding source**; see [KNOWN_LIMITATIONS](KNOWN_LIMITATIONS/KNOWN_LIMITATIONS.md). Nearest-available source is never presented as corresponding source.

### Note on the historical releases

Those releases did not include an offer of the mGBA source, and their third-party and display-filter notices were incomplete. That was our mistake, and we apologise. This repository is meant to correct it.

### Contact

Source requests, licensing or copyright questions (including from authors or rights holders of third-party works): **g07849090920@gmail.com**
