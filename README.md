# ExG Studio 下载与入门

ExG8 采集八路信号，经蓝牙发送到 ExG Hub，再通过 USB-C 数据线送到 Windows 电脑。当前试用版 **pilot-2026.12.18.1-PN-BIAS** 支持 Windows 10 / 11 x64。

**12 月 19 日更新了[试用范围与台架结果](STATUS_CN.md)，安装包版本不变。** 当前可用随版 MCP 和 HDF5 会话记录。MCP v1、LSL 联录和新版 HDF5 的验证使用 RB71 + B113 开发组合。若读到这组版本，请先联系维护人员，勿用本页安装包开始采集。

| 使用场景 | 从这里开始 |
|---|---|
| 第一次使用 | [打开一页 A4 试用指南](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/ExG8-Quick-Guide-CN.pdf)，核对设备版本、接线和首段录制结果。 |
| 手动下载安装 | [下载 Windows 安装包](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/ExG-Studio-Pilot-Windows-x64.exe)。安装后从桌面打开「ExG Studio 试用版」。 |
| 离线安装 | [下载完整离线包](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/ExG-Studio-Offline-Kit-Windows-x64.zip)，解压后打开「开始使用 ExG Studio.html」。 |
| 暂无设备 | 在回放页打开安装目录里的 Example，或[下载八路合成样例](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/ExG-Synthetic-Sample.zip)。 |
| 开发自己的界面或接入 Agent | 阅读 [SDK 与 MCP 指南](AGENT_CN.md)，或[下载 SDK 示例](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/ExG-Agent-SDK-Examples.zip)。 |

## 首次录制：先读版本，再选接法

仅供无人体连接的台架试用。**安装 Studio 不会更新设备固件。** 在「Hub USB-C」读取两台设备，按实际版本选择：

| ExG8 / Hub | 可用输入 |
|---|---|
| **0001 RB70 + 0001 A112** | 共参考或独立差分。差分支持关闭、固定中点和主动 BIAS。差分限 500 或 1,000 SPS，每段 1–30 秒。 |
| 0003 RB68 + 0004 B111 | B111 已确认。八路共参考或独立差分 P/N，差分 BIAS 仅可关闭。差分每路需要两根信号线，不能只接旧转接线的正端。 |
| 0003 RB68 + 0004 A110 | **不配套，请停止。** 请保留两板读回的版本并联系维护人员。 |
| 0003 RB67 + 0004 A110；0001 RB67 + 0001 B109 | 保留共参考，不支持独立差分。 |

先选 **500 SPS、×1、BIAS 关闭、5 秒**，录满应为 **2,500 帧**。检查停采、CRC 和回放。RB68 + B111 每段最长 30 秒，只开放 500 / 1,000 SPS；2 kSPS 曾出现源端队列溢出。以本页和本次下载的指南为准，勿沿用安装目录中的旧版 2 kSPS 示例。

[上版差分](https://github.com/Chunsn/ExG-Studio-Releases/releases/tag/pilot-2026.12.16.1-PN) · [历史共参考版](https://github.com/Chunsn/ExG-Studio-Releases/releases/tag/pilot-2026.12.12.2) · 版本对应的硬件组合及操作请参阅[中文入门](QUICKSTART_CN.md)。未签署 Authenticode 的安装包可与[文件校验清单](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.18.1-PN-BIAS/SHA256SUMS.txt)核对。

[试用范围和更新说明](STATUS_CN.md) · [本次发布](https://github.com/Chunsn/ExG-Studio-Releases/releases/tag/pilot-2026.12.18.1-PN-BIAS) · [历史版本](https://github.com/Chunsn/ExG-Studio-Releases/releases) · [当前版本清单](current.json) · [包装二维码](start-qr.png)

![ExG Studio 长期入口](start-qr.png)

[发行维护说明](RELEASING.md)
