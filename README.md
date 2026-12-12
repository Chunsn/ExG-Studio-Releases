# ExG Studio 下载与入门

ExG8 采集八路信号，经蓝牙发送到 ExG Hub，再通过 USB-C 数据线送到 Windows 电脑。当前试用版 **pilot-2026.12.12.2** 支持 Windows 10 / 11 x64。

| 使用场景 | 从这里开始 |
|---|---|
| 第一次使用 | [打开一页 A4 试用指南](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/ExG8-Quick-Guide-CN.pdf)，查看接线图、操作按钮和浅底波形。 |
| 在线安装 | [下载 Windows 安装包](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/ExG-Studio-Pilot-Windows-x64.exe)。安装后从桌面打开「ExG Studio 试用版」。 |
| 离线安装 | [下载完整离线包](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/ExG-Studio-Offline-Kit-Windows-x64.zip)，解压后打开「开始使用 ExG Studio.html」。收到安装 U 盘的用户可直接打开盘内同名文件。 |
| 暂无设备 | 在回放页打开安装目录里的 Example，或[下载八路合成样例](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/ExG-Synthetic-Sample.zip)。 |
| 开发自己的界面或接入 Agent | 阅读 [SDK 与 MCP 指南](AGENT_CN.md)，或[下载 SDK 示例](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/ExG-Agent-SDK-Examples.zip)。 |

首次试用可将时长设为 5 秒，选择八路外部共参考、2,000 SPS、×1、BIAS 关闭，录满应得到 10,000 帧。版本对应的硬件组合及操作请参阅[中文入门](QUICKSTART_CN.md)。未签署 Authenticode 的安装包可与[文件校验清单](https://github.com/Chunsn/ExG-Studio-Releases/releases/download/pilot-2026.12.12.2/SHA256SUMS.txt)核对。

[本次发布](https://github.com/Chunsn/ExG-Studio-Releases/releases/tag/pilot-2026.12.12.2) · [历史版本](https://github.com/Chunsn/ExG-Studio-Releases/releases) · [当前版本清单](current.json) · [包装二维码](start-qr.png)

![ExG Studio 长期入口](start-qr.png)

[发行维护说明](RELEASING.md)
