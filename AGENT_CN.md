# Python SDK、MCP v1 与 LSL

对应 `pilot-2026.12.19.2-MAINT`。所有设备操作限无人台架。使用前核对[设备兼容表](README.md)和[接线要求](QUICKSTART_CN.md)。软件维护和固件写入仅在 Studio 界面单独确认，不属于采集 MCP。

## MCP v1

1. 在安装目录运行 `START-HUB-SERVICE.cmd` 或先从 Studio 连接 Hub USB-C。LSL 联录请按下一节启动服务。同一时间只用一个采集服务。
2. 将客户端的标准输入输出启动命令指向安装目录下的 `MCP-V1.cmd`。不支持直接运行批处理的客户端可使用 `cmd.exe`，参数为 `/d`、`/c` 和该文件的完整路径。只配置一个控制客户端。旧版 `MCP-CONFIG.cmd` 保留独立配置，不同时注册两套同名工具。
3. 先查询 `exg_chain_capabilities`，用实际 target_id 做配对检查。依次核实绑定、接线、计划与确认条件。只提交一次采集请求，记住 request_id。查看状态、有限预览、事件和结果，核对 CRC 与停采状态。断线后先查询原任务。

12 个工具统一带 `exg_chain_` 前缀。可查 `capabilities`、`inspect`、`telemetry`，使用 `plan_capture`、`capture`、`status`、`preview`、`mark`、`stop`、`result`、`records`，仅在查明异常原因后用 `recover` 检查空闲。输入定义在安装目录 `software/exg_chain/contract-v1.json`。首次测试一律关闭 BIAS。

## LSL 波形及事件

在安装目录打开 Windows 命令提示符。确认原服务已退出，设备空闲，使用以下命令启动独立服务。需要联录时追加 `--recorder "本机可信路径\LabRecorderCLI.exe"`。LabRecorder 需另行安装。

```bat
runtime\python.exe -m exg_chain.serve_v1 --live --root "%LOCALAPPDATA%\ExG Studio Pilot\Hub" --lsl --watch-lsl
```

保持此窗口运行，再用 MCP v1 配对、规划和采集。选择同一会话的 Signals 和 Events。波形为有效通道的标称微伏，时间以电脑接收时刻估算。XDF 用于多流核对，HDF5 1.0 保留原码。请保存整个会话目录。LSL 默认关闭，启用时仅在受信任的隔离环境使用。停止前先核对任务结束和文件完整。实时更新存在空窗，不用于精确刺激或硬实时闭环。

## 旧版入口及 SDK 兼容性

0001 RB70 与 0001 A112 的差分请用 Studio，500 / 1000 SPS，每段 1–30 秒。首次关闭 BIAS。启用固定或主动 BIAS 需由操作者确认接线和无人体条件。SDK 示例保留原有共参考用法。

SDK 和 MCP 共用 Studio 的本机服务，一个任务只需一个启动请求。初次接入先读身份，核对已登记的 ExG8 与 ExG Hub，例如 ExG8 0003 与 Hub 0004（RB68／B111 或原组合 RB67／A110），或 ExG8 0001 与 Hub 0001（RB67／B109），处于空闲后再开始采集。B109／RB67 及 A108／RB66 支持七档增益和 device.telemetry 待机快照。兼容 Hub B107 配 ExG8 RB65；Hub A105 配 ExG8 RB64 继续按八路全开、BIAS 关闭运行。Hub 安装盘实验固件须先由维护人员恢复到采集版。

## Python 与命令行

仅限无人体台架。RB68 与 A110 不配套，遇到版本不符应停止。RB68 + B111 支持共参考和独立差分，限 500 / 1,000 SPS、每段最多 30 秒。差分请在 Studio 中操作，BIAS 关闭，接线见 [入门指南](QUICKSTART_CN.md)。

**本次独立下载的 SDK 示例**共参考默认使用 2 kSPS，RB68 / B111 使用 500 SPS；独立示例限制为 1–30 秒。解压 SDK，在安装目录运行以下命令（最后一条改为解压后的实际脚本路径，不要覆盖安装文件）：

```bat
runtime\python.exe pilot_tools.py analyze
runtime\python.exe pilot_tools.py inspect
runtime\python.exe "D:\SDK\pilot_tools.py" capture --seconds 5
```

`pilot_tools.py` 是可读、可修改的 Python SDK 调用示例。在自己的程序中可导入 `analyze(record, output)`、`connect()` 和异步 `capture(seconds)`。分析输出目录应为新目录。SDK 通过回环接口连接，核对八路帧序列、源端 CRC、独立回放和停采读回。遇到 HOLD 保留原记录，避免重复发送 START。

## 旧版 MCP 配置与样例分析

运行 **MCP-CONFIG.cmd** 输出当前安装路径对应的 JSON。将其中 `command` 与 `args` 填入客户端的 stdio MCP 配置即可。客户端若采用 TOML，也使用同一可执行文件及参数。无需把本地 endpoint 文件、令牌或采集记录发送给模型服务。

没有硬件时，在生成的参数列表末尾增加 `--sample-only`，然后调用 `exg_chain_analyze_example`。期望结果为 synthetic=true、2,500 帧和 5～12 Hz 八个主峰。该配置只开放样例分析。

给 Agent 的试用任务：

> 先调用 exg_chain_capabilities 和 exg_chain_inspect，核对身份。规划八路共参考、×1、BIAS 关闭、5 秒。默认 2 kSPS（10,000 帧），RB68 / B111 用 500 SPS（2,500 帧），启动一次并轮询 exg_chain_status。读取 exg_chain_result，报告帧数、CRC、停采状态及保存路径。异常时保留记录，等待指令再恢复。

工具顺序为 `exg_chain_plan_capture → exg_chain_capture → exg_chain_status → exg_chain_result`。主动终止调用 `exg_chain_stop` 并等待最终结果。只在设备状态明确时调用 `exg_chain_recover`。本版没有对外网开放的采集服务。


首次通过 MCP 连接实板时，先在 Windows 双击安装目录的 **START-HUB-SERVICE.cmd**，或在 Studio 中连接 Hub USB-C，再启动 Agent。独立服务负责完成有限时长的采集。Agent 退出、换模型或重连都可以由同一服务收尾。离线样例可直接运行。

## 通道与 BIAS

在 B107/RB65 上通过本地服务调用 capture.plan 时，可传 channels（1～8 的非空、非重复列表）及 bias（off、static、feedback）。读取设备身份与能力后再设置，并保留规划返回的列映射。主动反馈限无人体台架，启动配置须带真实操作确认 conditions.rld_no_body_bench_confirmed。

B109／RB67 的本机 RPC 支持 capture.prepare、capture.start、capture.release。准备和开始使用同一随机 32 位十六进制 owner，准备时 BIAS 关闭。状态为 ARMED 才能以同一采样率、掩码、增益、BIAS 和时长开始；准备本身不产生样本。空闲期间重复 prepare 续租，租期 15 秒。task.stop 暂停当前段，待尾包和 CRC 核验完成再开始下一段。结束时调用 capture.release 并核对 OFF。老固件和未请求准备的调用走原有单段启停流程。
