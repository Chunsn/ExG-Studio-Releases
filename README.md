# ExG Studio 试用下载

Windows 10/11 x64。下载后运行安装程序，即可离线回放样例或通过 USB-C Hub 采集。基础包无需账号、设备序列号或系统 Python。

**[下载 Windows x64 试用安装包](https://github.com/Chunsn/ExG-Studio-Pilot/releases/download/pilot-2026.12.10.1/ExG-Studio-Pilot-Windows-x64.exe)** · [版本与 SHA-256](https://github.com/Chunsn/ExG-Studio-Pilot/releases/tag/pilot-2026.12.10.1) · [历史版本](https://github.com/Chunsn/ExG-Studio-Pilot/releases)

| 使用场景 | 从哪里开始 | 预期结果 |
|---|---|---|
| 没有设备，先看数据 | 安装后在回放页打开安装目录的 Example。也可[单独下载样例](https://github.com/Chunsn/ExG-Studio-Pilot/releases/download/pilot-2026.12.10.1/ExG-Synthetic-Sample.zip)。 | 5 秒合成数据，八路主频为 5～12 Hz。 |
| 连接实板 | RevB 上电，将 Hub 用 USB-C 数据线接入电脑。打开桌面 ExG Studio 试用版，选择 Hub USB-C。 | RevB 0001 RB64 与 Hub 0001 A105 是本次验证组合。八路共参考、2 kSPS、×1，5 秒应收到 10,000 帧。 |
| 看基础指标 | 双击安装目录 ANALYZE-SAMPLE.cmd，或向 SDK 指定自己的记录目录。 | 逐通道 CSV 和 JSON，包含 RMS、峰峰值和主频。 |
| 接入 Agent 或自建 UI | 阅读 [Agent／SDK 说明](AGENT_CN.md) 或[下载示例代码](https://github.com/Chunsn/ExG-Studio-Pilot/releases/download/pilot-2026.12.10.1/ExG-Agent-SDK-Examples.zip)。 | 无设备可调用合成样例分析，有设备可通过同一个本地服务采集。 |

[中文入门](QUICKSTART_CN.md) · [当前版本清单](current.json) · [下载入口二维码](start-qr.png)

本次是试用发行。安装包未做 Windows Authenticode 签名，下载核对值见版本页。更新 Studio 会保留独立的数据目录。Hub 安装盘固件的验收进度与采集基线分开管理。
