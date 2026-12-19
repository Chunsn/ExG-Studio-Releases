# Python SDK 与 Agent 接入

本文对应 `pilot-2026.12.18.1-PN-BIAS`。请用随版 MCP 配置和实际返回的工具列表。开发版 MCP v1 的 12 个工具、LSL 波形与事件、HDF5 1.0 尚未随此安装包交付。需要保存原始记录时请复制完整会话目录。详见[版本差异与验收范围](STATUS_CN.md)。

0001 RB70 与 0001 A112 的差分请用 Studio，500 / 1000 SPS，每段 1–30 秒。首次关闭 BIAS。启用固定或主动 BIAS 需由操作者确认接线和无人体条件。SDK 示例保留原有共参考用法。

SDK 和 MCP 共用 Studio 的本机服务，一个任务只需一个启动请求。初次接入先读身份，核对已登记的 ExG8 与 ExG Hub，例如 ExG8 0003 与 Hub 0004（RB68／B111 或原组合 RB67／A110），或 ExG8 0001 与 Hub 0001（RB67／B109），处于空闲后再开始采集。B109／RB67 及 A108／RB66 支持七档增益和 device.telemetry 待机快照。兼容 Hub B107 配 ExG8 RB65；Hub A105 配 ExG8 RB64 继续按八路全开、BIAS 关闭运行。Hub 安装盘实验固件须先由维护人员恢复到采集版。

## Python 与命令行

仅限无人体台架。RB68 与 A110 不配套，遇到版本不符应停止。RB68 + B111 支持共参考和独立差分，限 500 / 1,000 SPS、每段最多 30 秒。差分请在 Studio 中操作，BIAS 关闭，接线见 [入门指南](QUICKSTART_CN.md)。

**本次独立下载的 SDK 示例**使用 500 SPS 共参考；安装目录自带的旧 capture 示例仍用 2 kSPS，不用于此组合。解压 SDK，在安装目录运行以下命令（最后一条改为解压后的实际脚本路径，不要覆盖安装文件）：

```bat
runtime\python.exe pilot_tools.py analyze
runtime\python.exe pilot_tools.py inspect
runtime\python.exe "D:\SDK\pilot_tools.py" capture --seconds 5
```

`pilot_tools.py` 是可读、可修改的 Python SDK 调用示例。在自己的程序中可导入 `analyze(record, output)`、`connect()` 和异步 `capture(seconds)`。分析输出目录应为新目录。SDK 通过回环接口连接，核对八路帧序列、源端 CRC、独立回放和停采读回。遇到 HOLD 保留原记录，避免重复发送 START。

## Codex、Claude 或其他支持 stdio MCP 的客户端

运行 **MCP-CONFIG.cmd** 输出当前安装路径对应的 JSON。将其中 `command` 与 `args` 填入客户端的 stdio MCP 配置即可。客户端若采用 TOML，也使用同一可执行文件及参数。无需把本地 endpoint 文件、令牌或采集记录发送给模型服务。

没有硬件时，在生成的参数列表末尾增加 `--sample-only`，然后调用 `exg_chain_analyze_example`。期望结果为 synthetic=true、2,500 帧和 5～12 Hz 八个主峰。该配置只开放样例分析。

给 Agent 的试用任务：

> 先调用 exg_chain_capabilities 和 exg_chain_inspect，核对身份。规划八路共参考、500 SPS、×1、BIAS 关闭、5 秒（2,500 帧），启动一次并轮询 exg_chain_status。读取 exg_chain_result，报告帧数、CRC、停采状态及保存路径。异常时保留记录，等待指令再恢复。

工具顺序为 `exg_chain_plan_capture → exg_chain_capture → exg_chain_status → exg_chain_result`。主动终止调用 `exg_chain_stop` 并等待最终结果。只在设备状态明确时调用 `exg_chain_recover`。本版没有对外网开放的采集服务。


首次通过 MCP 连接实板时，先在 Windows 双击安装目录的 **START-HUB-SERVICE.cmd**，或在 Studio 中连接 Hub USB-C，再启动 Agent。独立服务负责完成有限时长的采集。Agent 退出、换模型或重连都可以由同一服务收尾。离线样例可直接运行。

## 通道与 BIAS

在 B107/RB65 上通过本地服务调用 capture.plan 时，可传 channels（1～8 的非空、非重复列表）及 bias（off、static、feedback）。读取设备身份与能力后再设置，并保留规划返回的列映射。主动反馈限无人体台架，启动配置须带真实操作确认 conditions.rld_no_body_bench_confirmed。

B109／RB67 的本机 RPC 支持 capture.prepare、capture.start、capture.release。准备和开始使用同一随机 32 位十六进制 owner，准备时 BIAS 关闭。状态为 ARMED 才能以同一采样率、掩码、增益、BIAS 和时长开始；准备本身不产生样本。空闲期间重复 prepare 续租，租期 15 秒。task.stop 暂停当前段，待尾包和 CRC 核验完成再开始下一段。结束时调用 capture.release 并核对 OFF。老固件和未请求准备的调用走原有单段启停流程。
