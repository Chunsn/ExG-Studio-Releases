# Python SDK 与 Agent 接入

SDK 和 MCP 共用 Studio 的本机服务，一个任务只需一个启动请求。初次接入先读身份，确认设备为 RevB 0001 与 Hub 0001，处于空闲后再开始采集。

## Python 与命令行

无需配置系统 Python。在安装目录运行：

```bat
runtime\python.exe pilot_tools.py analyze
runtime\python.exe pilot_tools.py inspect
runtime\python.exe pilot_tools.py capture --seconds 5
```

`pilot_tools.py` 是可读、可修改的 Python SDK 调用示例。在自己的程序中可导入 `analyze(record, output)`、`connect()` 和异步 `capture(seconds)`。分析输出目录应为新目录。SDK 通过回环接口连接，核对八路帧序列、源端 CRC、独立回放和停采读回。遇到 HOLD 保留原记录，避免重复发送 START。

## Codex、Claude 或其他支持 stdio MCP 的客户端

运行 **MCP-CONFIG.cmd** 输出当前安装路径对应的 JSON。将其中 `command` 与 `args` 填入客户端的 stdio MCP 配置即可。客户端若采用 TOML，也使用同一可执行文件及参数。无需把本地 endpoint 文件、令牌或采集记录发送给模型服务。

没有硬件时，在生成的参数列表末尾增加 `--sample-only`，然后调用 `exg_chain_analyze_example`。期望结果为 synthetic=true、2,500 帧和 5～12 Hz 八个主峰。该配置只开放样例分析。

给 Agent 的试用任务：

> 先调用 exg_chain_capabilities 和 exg_chain_inspect，核对身份。规划八路共参考、2 kSPS、×1、5 秒，启动一次并轮询 exg_chain_status。读取 exg_chain_result，报告帧数、CRC、停采状态及保存路径。异常时保留记录，等待指令再恢复。

工具顺序为 `exg_chain_plan_capture → exg_chain_capture → exg_chain_status → exg_chain_result`。主动终止调用 `exg_chain_stop` 并等待最终结果。只在设备状态明确时调用 `exg_chain_recover`。本版没有对外网开放的采集服务。
